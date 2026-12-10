import argparse
import logging
from pathlib import Path

from src.cinema_analytics.pipeline import run
from src.cinema_analytics.validate import DataQualityError

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    parser = argparse.ArgumentParser(description="ETL de dados de filmes")
    parser.add_argument("--input-dir", type=Path, default=ROOT / "data" / "raw")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "data" / "processed")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    try:
        run(args.input_dir, args.output_dir)
    except (DataQualityError, OSError, ValueError):
        logging.getLogger(__name__).exception("Falha no ETL")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
