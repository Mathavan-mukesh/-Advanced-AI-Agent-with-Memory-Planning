# Advanced AI Agent with Memory & Planning using TinyLlama

## Overview
This project implements an AI chat agent powered by the TinyLlama language model running locally. The AI agent can:

- Remember past conversation history (up to the last 10 exchanges).
- Plan multi-step tasks when prompted by the user.
- Generate conversational responses using the model with context.

## Features
- **Memory**: Maintains a short-term conversation memory for better contextual replies.
- **Task Planning**: Detects planning requests and breaks them into actionable steps.
- **Local LLM**: Uses a local TinyLlama model for inference without internet dependency.

## Requirements
- Python 3.8+
- [llama-cpp-python](https://github.com/abetlen/llama-cpp-python) library
- A compatible TinyLlama model file (`.gguf` format)

## Setup
1. Clone the repo:

```bash
git clone https://github.com/Mathavan-mukesh/Model-Context-Protocol.git
cd Model-Context-Protocol


python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

python agent.py


Usage

    Start chatting with the AI via the command line interface.

    Type exit to quit.

    Try commands like:

        "Hello!"

        "Can you help me plan a weekend trip?"

        "What's the weather like today?"

