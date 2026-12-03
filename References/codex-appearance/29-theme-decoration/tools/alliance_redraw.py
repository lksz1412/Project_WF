"""Pack the three native Alliance chat frames and the two captured sword mounts."""
import argparse

from native_redraw import build_imagegen
from split_weapon_redraw import pack_alliance


def pack_preset(theme, preset, chat):
    return pack_alliance(preset, chat)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--caps-only", action="store_true",
                        help="Compatibility option. Rebuild the continuous frame and its native pieces together.")
    parser.parse_args()
    build_imagegen("alliance", "#2A4A9A", pack_preset=pack_preset, source_record_name="round2-sources.json")
