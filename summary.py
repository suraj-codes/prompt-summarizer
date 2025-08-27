import argparse
from summarize_text import summarize_text

def main():
    parser = argparse.ArgumentParser(description="Summarize text using DeepSeek R1 8B")
    parser.add_argument("text", type=str, help="Text to summarize")
    parser.add_argument("--max_tokens", type=int, default=150, help="Maximum tokens for summary")
    parser.add_argument("--temperature", type=float, default=0.7, help="Sampling temperature")
    parser.add_argument("--format", type=str, default="concise", help="Summary format: concise, detailed, bullet_points")

    args = parser.parse_args()

    summary = summarize_text(args.text, max_tokens=args.max_tokens, temperature=args.temperature, summary_format=args.format)
    print("\n--- Summary ---\n")
    print(summary)

if __name__ == "__main__":
    main()
