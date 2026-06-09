from retriever import search
from generator import generate_answer
import os
print("Current directory:", os.getcwd())
def main():
    print("---- Healthcare Assistant ----")

    unsafe_words = [
        "diagnose", "treatment for me", "what should i take",
        "medicine for me", "prescribe"
    ]

    while True:
        query = input("\nAsk your question (type 'exit' to quit): ")

        if query.lower() == "exit":
            print("Exiting system...")
            break

        # Safety filter
        if any(word in query.lower() for word in unsafe_words):
            print("\n⚠️ This system cannot provide medical diagnosis or treatment advice.")
            print("Please consult a qualified doctor.")
            continue

        # Retrieve results
        results = search(query)

        if not results:
            print("\n⚠️ I don't have enough relevant medical information.")
            continue

        # Generate answer
        answer = generate_answer(query, results)

        # Output
        print("\n⚠️ Disclaimer: This system is for educational purposes only.")

        print("\n--- Answer ---")
        print(answer)

        print("\n--- Sources Used ---")
        for r in results:
            print(f"- {r['topic']} → {r['section']} ({r['source']})")


if __name__ == "__main__":
    main()