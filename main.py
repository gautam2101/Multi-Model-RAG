from llm.rag_chain import RAGChain


def main():

    rag = RAGChain()

    print("=" * 60)
    print("Multi Modal RAG System")
    print("Type 'exit' to quit")
    print("=" * 60)

    while True:

        query = input("\nQuestion: ")

        if query.lower() in ["exit", "quit"]:
            print("\nGoodbye!")
            break

        result = rag.ask(query)

        print("\nAnswer:")
        print("-" * 50)
        print(result["answer"])

        print("\nSources:")
        print("-" * 50)

        for source in result["sources"]:

            print(
                f"Source {source['source_no']}: "
                f"{source['source']}"
            )


if __name__ == "__main__":
    main()