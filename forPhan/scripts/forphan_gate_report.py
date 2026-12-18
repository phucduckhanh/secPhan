"""Report current forPhan release evidence."""
from check import report
import json

if __name__ == "__main__":
    print(json.dumps(report(), indent=2, ensure_ascii=False))
