#!usr/bin/env python3

"""CLI used by the /sonar-scan, /sonar-fix commands."""
import argparse
import dataclasses
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from sonar_client import SonarQubeClient
from sonar_config import (
PROJECTS, SEVERITY_ALIASES, SOFTWARE_QUALITIES, SONAR_BASE_URL, SONAR_PAT, TYPE_TO_QUALITY,
)

