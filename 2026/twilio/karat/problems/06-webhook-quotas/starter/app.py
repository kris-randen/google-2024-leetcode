import json
import sys
from pathlib import Path

from service import run


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 app.py sample.json")
    request = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(json.dumps(run(request), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
