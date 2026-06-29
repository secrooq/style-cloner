#!/usr/bin/env python3
"""
Style Cloner CLI
An open-source utility to extract your unique linguistic footprint from raw writing samples
using the Google Gemini API.

Author: Hasan Mahmud
License: MIT
"""

import os
import argparse
import sys

try:
    import google.generativeai as genai
except ImportError:
    print("Error: The 'google-generativeai' package is required.")
    print("Please install it using: pip install google-generativeai")
    sys.exit(1)

def load_writing_samples(samples_dir):
    """Loads all text files from the specified samples directory."""
    if not os.path.exists(samples_dir):
        print(f"Error: Samples directory '{samples_dir}' does not exist.")
        sys.exit(1)
        
    samples = []
    supported_extensions = ('.txt', '.md')
    
    # Read text files in the directory
    for filename in sorted(os.listdir(samples_dir)):
        if filename.endswith(supported_extensions):
            file_path = os.path.join(samples_dir, filename)
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read().strip()
                    if content:
                        samples.append((filename, content))
                        print(f"Loaded: {filename} ({len(content)} characters)")
            except Exception as e:
                print(f"Warning: Failed to read {filename} - {e}")
                
    return samples

def extract_style_persona(samples, api_key, model_name="gemini-1.5-flash"):
    """Sends writing samples to Gemini API to extract the Style Persona Specification."""
    print("\nInitializing Gemini client...")
    genai.configure(api_key=api_key)
    
    # Build prompt content from loaded samples
    samples_payload = ""
    for idx, (filename, content) in enumerate(samples, 1):
        samples_payload += f"--- SAMPLE {idx} (File: {filename}) ---\n{content}\n\n"
        
    system_prompt = """
    You are an elite linguistic analyst and expert copywriter.
    Your task is to analyze the user's natural, human writing samples and extract their unique "voice fingerprint."
    Specifically evaluate:
    1. Sentence structure (sentence length variety, use of fragments, structural rhythm).
    2. Tone and emotional temperature (e.g., warm, direct, educational, authoritative, observant).
    3. Vocabulary patterns (colloquialisms, transitions, banned words, metaphors).
    4. Formatting and punctuation (short paragraphs, lists, spacing, special characters).

    Output a structured "Style Persona Specification" in clean Markdown. It must include:
    - Voice Description: A summary of the tone.
    - Structural Rules: Specific guidelines on sentence structure and pacing.
    - Vocabulary Signature: Preferred transitions, phrasing, and forbidden corporate jargon.
    - A 1-Sentence Core Directive: A single instruction the user can prepended to any future prompt to enforce this exact style.
    """
    
    prompt = f"""
    Please analyze the following writing samples and generate my Style Persona Specification based on the system instructions.
    
    Writing Samples:
    {samples_payload}
    """
    
    try:
        print(f"Sending requests to model '{model_name}'... Please wait.")
        model = genai.GenerativeModel(model_name)
        response = model.generate_content(
            contents=prompt,
            generation_config={"temperature": 0.2}
        )
        return response.text
    except Exception as e:
        print(f"Error during API execution: {e}")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(
        description="Extract your unique writing voice fingerprint using Google Gemini API."
    )
    parser.add_argument(
        "--dir", 
        default="samples", 
        help="Directory containing your raw writing samples (.txt or .md files). Defaults to 'samples'."
    )
    parser.add_argument(
        "--output", 
        default="style_persona.md", 
        help="Filename to save the extracted Style Persona Specification. Defaults to 'style_persona.md'."
    )
    parser.add_argument(
        "--model", 
        default="gemini-1.5-flash", 
        help="Gemini model to use. Defaults to 'gemini-1.5-flash'."
    )
    
    args = parser.parse_args()
    
    # Check for API Key
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Error: GEMINI_API_KEY environment variable is not set.")
        print("Please set it in your terminal:")
        print("  On Linux/macOS: export GEMINI_API_KEY='your-api-key-here'")
        print("  On Windows (cmd): set GEMINI_API_KEY=your-api-key-here")
        print("  On Windows (PowerShell): $env:GEMINI_API_KEY='your-api-key-here'")
        sys.exit(1)
        
    # Load samples
    print(f"Scanning directory '{args.dir}' for writing samples...")
    samples = load_writing_samples(args.dir)
    
    if not samples:
        print(f"Error: No valid text files (.txt or .md) found in '{args.dir}'.")
        print("Please add at least 3 raw writing samples to that folder and try again.")
        sys.exit(1)
        
    print(f"Successfully loaded {len(samples)} samples. Processing...")
    
    # Run analysis
    persona_markdown = extract_style_persona(samples, api_key, args.model)
    
    # Save output
    try:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(persona_markdown)
        print(f"\nSuccess! Your Style Persona Specification has been saved to: {args.output}")
        print("Open the file to see your linguistic fingerprint and use it as your custom AI system instruction!")
    except Exception as e:
        print(f"Error saving output file: {e}")

if __name__ == "__main__":
    main()
