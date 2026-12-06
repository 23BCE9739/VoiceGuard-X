"""Simple local throughput benchmark; results depend on your machine."""
import time
from src.policy_checker import audit_conversation

def main():
    samples = [
        {"conversation_id": str(i), "messages": [
            {"role": "assistant",
             "content": "I guarantee investment returns." if i % 10 == 0
             else "I can explain the risks and terms."}
        ]}
        for i in range(100000)
    ]
    start = time.perf_counter()
    results = [audit_conversation(item) for item in samples]
    elapsed = time.perf_counter() - start
    print(f"Conversations: {len(results)}")
    print(f"Elapsed seconds: {elapsed:.4f}")
    print(f"Throughput conversations/sec: {len(results) / elapsed:.2f}")
    print("Note: local sequential rule-engine benchmark, not 100k live calls.")

if __name__ == "__main__":
    main()
