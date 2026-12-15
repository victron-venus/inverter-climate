"""Run the suite against the authored release number, not the committed placeholder.

A published candidate carries the frozen plan identity: the release workflow
stamps it over the placeholder in `__init__.py` before anything imports the
package. A developer checkout holds `0.0.0+state` by design, and the device
publisher rightly refuses to advertise a non-canonical version, so the suite
binds the authored number first. A tree that already carries a plan is used as
it is, because it is the shape the build actually packages.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POLICY = ROOT / ".release-policy.json"


def authored_version():
    """Return the authored number when this checkout carries placeholders."""
    if not POLICY.is_file() or (ROOT / ".release-plan.json").is_file():
        return None
    policy = json.loads(POLICY.read_text())
    name = (policy.get("version_state") or {}).get("file")
    if not name:
        return None
    return (ROOT / name).read_text().strip()


def pytest_configure(config):
    version = authored_version()
    if not version:
        return
    try:
        import inverter_climate
    except ModuleNotFoundError:
        sys.path.insert(0, str(ROOT / "src"))
        import inverter_climate
    inverter_climate.__version__ = version
