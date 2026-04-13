import json
import ast
import os
import sys
from typing import Dict, List, Optional, Any, Tuple, Union
from dataclasses import dataclass, asdict
from openapi_spec_validator import validate

try:
    from rich.console import Console
    from rich.table import Table
    from rich.panel import Panel
    from rich.text import Text
    from rich.style import Style
    HAS_RICH = True
except ImportError:
    HAS_RICH = False

try:
    import click
    HAS_CLICK = True
except ImportError:
    HAS_CLICK = False


@dataclass
class APIEndpoint:
    """Represents a single discovered API endpoint."""
    method: str
    path: str
    description: str
    summary: str = ""
    status_codes: List[int] = None

    def __post_init__(self):
        if self.status_codes is None:
            self.status_codes = [200]


@dataclass
class ScanReport:
    """Represents the