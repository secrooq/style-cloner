# Style Cloner CLI 🧪

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Gemini API](https://img.shields.io/badge/Powered%20By-Google%20Gemini-blue.svg)](https://ai.google.dev/)
[![Gumroad Product](https://img.shields.io/badge/Product-Gumroad%20Store-cyan.svg)](https://secrooq.gumroad.com/l/humanizer-toolkit)

An elegant, open-source command-line utility to extract and clone your unique human writing footprint. Stop publishing generic, corporate, or preachy AI copy—analyze your natural writing samples and generate a custom **Style Persona Specification** to guide Claude, ChatGPT, and Gemini.

---

## 🛑 The Problem: Sterile, Robotic AI Copy

Standard Large Language Models (LLMs) default to the "statistical average" of the web, resulting in highly repetitive corporate jargon (such as *"delve"*, *"moreover"*, *"revolutionize"*, and *"tapestry"*). 

This tool reads your raw, hand-written text samples, analyzes your structural cadence, tone, formatting, and vocabulary patterns, and outputs a structured **Style Persona Blueprint** in markdown. You can paste this blueprint straight into your AI system instructions to make them write exactly like you.

---

## ⚡ Quick Start

### 1. Installation
Clone this repository and install the official Google Generative AI SDK:
```bash
git clone https://github.com/your-username/style-cloner.git
cd style-cloner
pip install google-generativeai

```

### 2. Set Your API Key

Export your Google Gemini API key as an environment variable:

```bash
# On Linux/macOS
export GEMINI_API_KEY="your-api-key-here"

# On Windows (CMD)
set GEMINI_API_KEY=your-api-key-here

# On Windows (PowerShell)
$env:GEMINI_API_KEY="your-api-key-here"

```

### 3. Add Your Writing Samples

Create a folder named `samples` in the directory and place 3 to 5 text files (`.txt` or `.md`) of your natural writing (such as warm emails, hand-written blog posts, or chat transcripts):

```bash
mkdir samples
# Place your sample1.txt, sample2.txt, sample3.txt files inside this folder

```

### 4. Run the Tool

Run the script to extract your linguistic fingerprint:

```bash
python style_cloner.py

```

This will scan your samples, run the extraction prompt on the Gemini API, and output a clean markdown file named `style_persona.md`.

---

## 🎁 Upgrade to the Premium Blueprint!

Looking for production-ready copy templates, advanced formatting guardrails, and highly optimized B2B copywriting blueprints?

Get the full **[HUMANIZER: The Un-Robotic AI Copywriting Toolkit](https://secrooq.gumroad.com/l/humanizer-toolkit)** on Gumroad!

### What’s Inside the Premium Toolkit:

* **The De-Cringer Banned Word Registry:** 20+ corporate filler words to instantly ban from your codebase.
* **The Secure System Formatting Guardrails:** Deeply nested, copy-paste formatting rules to force structural variety.
* **Production-Ready Blueprints:** Highly optimized, tested prompts for high-converting email newsletters, zero-preach LinkedIn thought leadership, and desire-driven landing pages.
* **Full PDF Version:** Formatted, exported, and ready to read on any device.

👉 **[Download the Premium HUMANIZER Toolkit on Gumroad ($5 Suggested / $0+ PWYW)](https://secrooq.gumroad.com/l/humanizer-toolkit)**

---

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.
