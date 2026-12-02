"""Measure Horde's shipped native parts and write its redraw acceptance checks."""
import sys

from native_redraw_verify import main


if __name__ == "__main__":
    sys.exit(main("horde"))
