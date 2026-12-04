"""Execute the unchanged status checker with an explicit staged Themes input binding."""
import argparse
from pathlib import Path
import runpy
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("theme")
    parser.add_argument("--parts", type=Path, required=True, help="staged Themes directory")
    args = parser.parse_args()
    original = Path(__file__).with_name("status_strip_check.py")
    namespace = runpy.run_path(str(original), run_name="staged_original_status_checker")
    entry = namespace["main"]
    entry.__globals__["PARTS"] = args.parts.resolve()
    sys.argv = [str(original), args.theme]
    return entry()


if __name__ == "__main__":
    sys.exit(main())
