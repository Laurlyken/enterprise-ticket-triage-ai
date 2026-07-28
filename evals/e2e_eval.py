import asyncio
import json
from pathlib import Path

from app.service import triage_ticket


async def main() -> None:
    rows = [json.loads(line) for line in Path("evals/golden.jsonl").read_text().splitlines() if line.strip()]
    passed = 0
    for row in rows:
        result = await triage_ticket({"title": row["title"], "description": row["description"]})
        final = result["final_response"]
        ok = (
            final["category"] == row["expected_category"]
            and final["priority"] in row["expected_priority"]
            and final["assigned_team"] == row["expected_team"]
        )
        passed += int(ok)
        print("PASS" if ok else "FAIL", row["title"], final["category"], final["priority"], final["assigned_team"])
    print(f"{passed}/{len(rows)} passed")


if __name__ == "__main__":
    asyncio.run(main())
