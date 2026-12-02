"""Measure the shipped dwarf redraw with the native acceptance checks."""
import sys

from native_redraw_verify import main


if __name__=="__main__":
    sys.exit(main("dwarf"))
