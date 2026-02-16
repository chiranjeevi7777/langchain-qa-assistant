"""CLI Application Entrypoint."""

import argparse
import sys
import logging
from pathlib import Path

project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from langchain_demo.config import get_groq_api_key
from langchain_demo.ingest import build_index
from langchain_demo.agent import run_agent_loop

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
)
logger = logging.getLogger(__name__)


def main():
    """Main CLI entrypoint."""
    parser = argparse.ArgumentParser(
        description="Simple Q&A Assistant.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python app.py index              # Build the index
  python app.py chat               # Start chat mode
  python app.py chat --debug       # Chat with debug output
        """,
    )

    subparsers = parser.add_subparsers(dest="command", help="Command to run")

    index_parser = subparsers.add_parser("index", help="Build the index")
    
    chat_parser = subparsers.add_parser("chat", help="Start chat mode")
    chat_parser.add_argument("--debug", action="store_true", help="Enable debug logging")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(0)

    try:
        get_groq_api_key()
    except ValueError as e:
        logger.error(str(e))
        sys.exit(1)

    if args.command == "index":
        try:
            logger.info("=" * 60)
            logger.info("Building Index...")
            logger.info("=" * 60 + "\n")
            build_index()
            logger.info("=" * 60)
            logger.info("✅ Done! Run: python app.py chat")
            logger.info("=" * 60)

        except Exception as e:
            logger.error(f"❌ Error: {e}")
            sys.exit(1)

    elif args.command == "chat":
        try:
            logger.info("=" * 60)
            logger.info("Chat Mode")
            logger.info("=" * 60 + "\n")

            if args.debug:
                logger.info("Debug mode enabled.\n")

            run_agent_loop(debug=args.debug)

        except FileNotFoundError as e:
            logger.error(f"❌ {e}")
            logger.error("Run: python app.py index")
            sys.exit(1)
        except KeyboardInterrupt:
            logger.info("\n✅ Goodbye!")
            sys.exit(0)
        except Exception as e:
            logger.error(f"❌ Error: {e}")
            sys.exit(1)


if __name__ == "__main__":
    main()
