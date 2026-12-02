"""Measure Horde's shipped native parts and write its redraw acceptance checks."""
import sys

from native_redraw_verify import main
from captured_weapon_checks import verify_faction


if __name__ == "__main__":
    sys.exit(main("horde", additional_checks=lambda *args: verify_faction("horde", *args)))
