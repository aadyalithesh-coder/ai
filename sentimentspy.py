import time
import sys
from textblob import TextBlob
from colorama import Fore, Style, init

# Initialize colorama so colors reset automatically after each print
init(autoreset=True)

# Global data structures to store session data
conversation_history = []
sentiment_counts = {
    "positive": 0,
    "negative": 0,
    "neutral": 0
}


# 1. Define Functions
def show_processing_animation():
    """Displays a simple spy-themed loading animation."""
    print(Fore.CYAN + "Decrypting transmission", end="")
    for _ in range(4):
        time.sleep(0.3)
        print(Fore.CYAN + ".", end="")
        sys.stdout.flush()
    print("\n")


def analyze_sentiment(text):
    """Analyzes sentiment using TextBlob and returns label, polarity, and color."""
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity

    if polarity > 0.1:
        sentiment = "positive"
        color = Fore.GREEN
    elif polarity < -0.1:
        sentiment = "negative"
        color = Fore.RED
    else:
        sentiment = "neutral"
        color = Fore.YELLOW

    # Update global counters and history
    sentiment_counts[sentiment] += 1
    conversation_history.append({
        "text": text,
        "sentiment": sentiment,
        "polarity": polarity
    })

    return sentiment, polarity, color


def execute_command(command):
    """Handles special chatbot commands: summary, reset, history, and help."""
    cmd = command.lower().strip()

    if cmd == "summary":
        print(Fore.MAGENTA + "\n--- CURRENT INTEL SUMMARY ---")
        print(f"{Fore.GREEN}Positive messages: {sentiment_counts['positive']}")
        print(f"{Fore.RED}Negative messages: {sentiment_counts['negative']}")
        print(f"{Fore.YELLOW}Neutral messages:  {sentiment_counts['neutral']}")
        print(Fore.MAGENTA + "-----------------------------\n")

    elif cmd == "reset":
        conversation_history.clear()
        sentiment_counts["positive"] = 0
        sentiment_counts["negative"] = 0
        sentiment_counts["neutral"] = 0
        print(Fore.CYAN + "\n[SYSTEM RESET] All mission logs and counters have been wiped.\n")

    elif cmd == "history":
        print(Fore.MAGENTA + "\n--- TRANSMISSION HISTORY ---")
        if not conversation_history:
            print("No transmissions recorded yet.")
        else:
            for idx, entry in enumerate(conversation_history, 1):
                color = Fore.GREEN if entry["sentiment"] == "positive" else (
                    Fore.RED if entry["sentiment"] == "negative" else Fore.YELLOW
                )
                print(f"{idx}. \"{entry['text']}\" -> {color}{entry['sentiment'].upper()} (Score: {entry['polarity']:.2f})")
        print(Fore.MAGENTA + "----------------------------\n")

    elif cmd == "help":
        print(Fore.CYAN + "\nAvailable Agent Commands:")
        print("  summary - Displays the current sentiment analysis summary.")
        print("  reset   - Resets all stored conversation history and counters.")
        print("  history - Displays all previous messages and their analyses.")
        print("  help    - Lists available commands.")
        print("  exit    - Terminates the session and generates the final report.\n")


def get_valid_name():
    """Prompts the user for their name, ensuring it contains only alphabetic characters."""
    while True:
        name = input(Fore.CYAN + "Enter your Agent Codename (letters only): ").strip()
        if name.isalpha():
            return name
        else:
            print(Fore.RED + "Invalid codename. Please use alphabetic characters only (no spaces or numbers).")


def generate_final_report(agent_name):
    """Prints the final summary report when the user exits."""
    total = sum(sentiment_counts.values())
    print(Fore.MAGENTA + "\n========================================")
    print(Fore.MAGENTA + f"   FINAL MISSION REPORT: AGENT {agent_name.upper()}")
    print(Fore.MAGENTA + "========================================")
    print(f"Total Messages Analyzed: {total}")
    print(f"{Fore.GREEN}Positive Sentiments:     {sentiment_counts['positive']}")
    print(f"{Fore.RED}Negative Sentiments:     {sentiment_counts['negative']}")
    print(f"{Fore.YELLOW}Neutral Sentiments:      {sentiment_counts['neutral']}")
    print(Fore.MAGENTA + "========================================\n")


# 2. Main Chatbot Loop
def main():
    print(Fore.CYAN + "=== WELCOME TO THE COVERT SENTIMENT ANALYZER ===")
    agent_name = get_valid_name()
    print(Fore.GREEN + f"\nWelcome, Agent {agent_name}. Secure channel established.")
    print(Fore.CYAN + "Type any sentence to analyze its sentiment, or type 'help' for commands.\n")

    commands = {"summary", "reset", "history", "help"}

    while True:
        user_input = input(Style.BRIGHT + f"Agent {agent_name} > ").strip()

        if not user_input:
            continue

        # Check for exit condition
        if user_input.lower() == "exit":
            generate_final_report(agent_name)
            print(Fore.CYAN + "Connection terminated. Stay safe, Agent.")
            break

        # Check for special commands
        if user_input.lower() in commands:
            execute_command(user_input)
            continue

        # 3. Visual Feedback & Sentiment Analysis
        show_processing_animation()
        sentiment, polarity, color = analyze_sentiment(user_input)

        # Determine sentiment strength description
        strength = "Strong" if abs(polarity) > 0.5 else "Moderate"
        if sentiment == "neutral":
            strength = "Balanced"

        print(f"Analysis Result: {color}{strength} {sentiment.upper()} sentiment detected!")
        print(f"Polarity Score:  {color}{polarity:.2f}\n")


if __name__ == "__main__":
    main()