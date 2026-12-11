import sys

from src.ingest import build_index
from src.rag import answer


def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py data/your_file.pdf")
        return

    index = build_index(sys.argv[1])
    print("Ready! Ask questions (type 'exit' to quit).\n")

    while True:
        q = input("You: ").strip()
        if q.lower() in {"exit", "quit", ""}:
            break
        result = answer(q, index)
        print(result.keys())
        print(f"\nBot: {result['answer']}")
        print(f"Sources: pages {result['sources']}\n")


if __name__ == "__main__":
    main()
