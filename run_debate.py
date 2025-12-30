import time
import json

LOG_FILE = f"debate_log_{int(time.time())}.jsonl"

def log_event(event, data):
    with open(LOG_FILE, "a") as f:
        f.write(json.dumps({
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "event": event,
            "data": data
        }) + "\n")


# Persistent agent responses (fixed repetition bug)
AGENT_A_LINES = []
AGENT_B_LINES = []

def setup_responses(topic):
    global AGENT_A_LINES, AGENT_B_LINES

    AGENT_A_LINES = [
        f"AI should be regulated because it affects human safety in {topic}.",
        "Medical-style regulation ensures accountability and trust.",
        "High-risk AI systems can cause real-world harm.",
        "Risk-based regulation protects society."
    ]

    AGENT_B_LINES = [
        f"Overregulation of AI in {topic} can restrict innovation.",
        "Philosophical freedom is necessary for progress.",
        "History shows excessive regulation slows development.",
        "Ethics should guide AI, not strict laws."
    ]

def get_agent_response(agent):
    if agent == "AgentA":
        return AGENT_A_LINES.pop(0)
    else:
        return AGENT_B_LINES.pop(0)


def main():
    topic = input("Enter topic for debate: ").strip()

    if len(topic) < 10:
        print("Topic is too short. Please enter a valid topic.")
        return

    setup_responses(topic)

    print("\nStarting debate between AgentA (Scientist) and AgentB (Philosopher)...\n")

    state = {
        "round": 0,
        "current_turn": "AgentA",
        "seen_arguments": set(),
        "turns": []
    }

    for i in range(8):
        expected_turn = "AgentA" if i % 2 == 0 else "AgentB"

        # Turn enforcement
        if state["current_turn"] != expected_turn:
            raise Exception("Turn order violation detected")

        response = get_agent_response(expected_turn)

        # Repetition check
        if response in state["seen_arguments"]:
            raise Exception("Repeated argument detected")

        state["seen_arguments"].add(response)
        state["round"] += 1

        turn_data = {
            "round": state["round"],
            "agent": expected_turn,
            "text": response
        }

        state["turns"].append(turn_data)

        print(f"[Round {state['round']}] {expected_turn}: {response}")
        log_event("turn", turn_data)

        # Switch turn
        state["current_turn"] = "AgentB" if expected_turn == "AgentA" else "AgentA"

    # Judge Node
    print("\n[Judge] Summary:")
    print("The debate focused on AI regulation, safety, ethics, and innovation.")

    print("[Judge] Winner: AgentA")
    print("Reason: AgentA presented safety-focused and structured arguments.")

    log_event("judge", {
        "winner": "AgentA",
        "reason": "Safety-oriented and risk-based arguments"
    })


if __name__ == "__main__":
    main()
