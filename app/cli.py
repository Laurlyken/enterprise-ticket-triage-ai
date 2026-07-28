import argparse
import asyncio
import json

from app.service import triage_ticket


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run the ticket triage graph")
    parser.add_argument("--title", default="Support request")
    parser.add_argument("--ticket", required=True, help="Ticket description")
    parser.add_argument("--tier", default="standard")
    return parser.parse_args()


async def _run() -> None:
    args = parse_args()
    result = await triage_ticket({"title": args.title, "description": args.ticket, "customer_tier": args.tier})
    print(json.dumps(result.get("final_response", {}), indent=2))
    print("\nTRACE")
    for entry in result.get("step_log", []):
        print(f"- {entry}")


def main() -> None:
    asyncio.run(_run())


if __name__ == "__main__":
    main()
