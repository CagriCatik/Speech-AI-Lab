import argparse
import asyncio
from pathlib import Path

from kopru.adapters.fakes import FakeClient, FakeClock, FakeDirectory, RulePlanner
from kopru.config import load_pack
from kopru.orchestrator.service import Orchestrator


async def chat(pack_path: Path) -> None:
    pack = load_pack(pack_path)
    service = Orchestrator(FakeDirectory(pack.agents), FakeClient(), RulePlanner(),
                           FakeClock(), pack.language)
    while True:
        try:
            text = input("> ")
        except (EOFError, KeyboardInterrupt):
            return
        if text.strip() in {"quit", "exit"}:
            return
        await service.submit(text)
        while (item := service.conversation.next_announcement()) is not None:
            print(item.text)

def main() -> None:
    parser = argparse.ArgumentParser(prog="kopru")
    commands = parser.add_subparsers(dest="command", required=True)
    command = commands.add_parser("chat")
    command.add_argument("--fake", action="store_true", required=True)
    command.add_argument("--pack", type=Path, default=Path("packs/wissen/pack.yaml"))
    args = parser.parse_args()
    asyncio.run(chat(args.pack))

if __name__ == "__main__":
    main()

