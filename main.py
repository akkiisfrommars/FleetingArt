import argparse
from ephemeral_art_generator import ConceptualBlendingEngine
from ephemeral_art_generator.utils import format_prompt

def main():
    parser = argparse.ArgumentParser(description='AI-Powered Ephemeral Art Prompt Generator')
    parser.add_argument('--count', type=int, default=1, help='Number of prompts to generate')
    args = parser.parse_args()

    engine = ConceptualBlendingEngine()

    print("--- Ephemeral Art Prompt Generator ---")
    for i in range(args.count):
        raw_prompt = engine.combine_elements()
        formatted_prompt = format_prompt(raw_prompt)
        print(f"\nPrompt {i+1}:\n{formatted_prompt}")
    print("\n------------------------------------")

if __name__ == "__main__":
    main()
