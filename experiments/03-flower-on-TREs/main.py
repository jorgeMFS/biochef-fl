#!/usr/bin/env python3

from pathlib import Path
import sys

DEPLOYMENT_APP = Path(__file__).resolve().parent / "flowerapp"
if str(DEPLOYMENT_APP) not in sys.path:
    sys.path.insert(0, str(DEPLOYMENT_APP))

from fair_fuse_flower.core import main


if __name__ == "__main__":
    main()
