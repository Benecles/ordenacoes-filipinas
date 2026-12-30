#!/usr/bin/env python3
"""Fill the reading times on the Contratos front from the finished lesson pages.

    python3 tools/fronts/contratos_minutes.py

The front renderer takes each time from tools/reading_time.py, so rendering again is all it takes;
lessons whose page is still missing keep the "— min" placeholder.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.fronts.front import write

write('teoria-geral-dos-contratos')
