import json
import logging
from datetime import datetime, timezone
from pathlib import Path

from .extract import extract
from .transform import language_summary, movie_ratings
from .validate import validate

logger = logging.getLogger(__name__)


def run(input_dir: Path, output_dir: Path) -> dict:
    logger.info("Extraindo dados de %s", input_dir)
    data = extract(input_dir)
    counts = validate(data)
    logger.info("Validação concluída: %s", counts)
    outputs = {
        "movie_ratings": movie_ratings(data["ratings"], data["movies"]),
        "language_summary": language_summary(data["tmdb"]),
    }
    output_dir.mkdir(parents=True, exist_ok=True)
    for name, frame in outputs.items():
        target = output_dir / f"{name}.csv"
        temporary = target.with_suffix(".csv.tmp")
        frame.to_csv(temporary, index=False)
        temporary.replace(target)
        logger.info("Gerado %s (%d linhas)", target, len(frame))
    report = {
        "status": "passed",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "input_rows": counts,
        "output_rows": {name: len(frame) for name, frame in outputs.items()},
    }
    target = output_dir / "quality_report.json"
    temporary = target.with_suffix(".json.tmp")
    temporary.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(target)
    logger.info("Pipeline concluído")
    return report
