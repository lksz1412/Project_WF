"""Pack the three independently painted undead atlases at native resolution."""
from native_redraw import build_imagegen


if __name__ == "__main__":
    build_imagegen("undead", "#101211")
