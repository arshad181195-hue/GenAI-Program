"""
Run SmolLM2-135M-Instruct locally and chat with it.

Run from the Week 1 folder:
    python .\\HFsmollm2.py
"""

from pathlib import Path
from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

# courseAI\Model\smollm2 (one folder up from this script)
MODEL_PATH = str(Path(__file__).resolve().parent.parent / "Model" / "smollm2")

print("Loading model...")
tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)
model = AutoModelForCausalLM.from_pretrained(MODEL_PATH)
model.eval()
print("Model loaded. Type your message (or 'exit' to quit).\n")

# Conversation history so the model remembers earlier messages
messages = [
    {"role": "system", "content": "You are a helpful assistant."}
]

while True:
    user_input = input("You: ").strip()
    if user_input.lower() in ("exit", "quit"):
        break
    if not user_input:
        continue

    messages.append({"role": "user", "content": user_input})

    # Format the conversation the way the model was trained to read it.
    # Returns a dict with "input_ids" and "attention_mask".
    inputs = tokenizer.apply_chat_template(
        messages,
        add_generation_prompt=True,
        return_tensors="pt",
        return_dict=True,
    )

    with torch.no_grad():
        output_ids = model.generate(
            **inputs,
            max_new_tokens=200,      # max length of the reply
            do_sample=True,
            temperature=0.7,         # lower = more focused, higher = more creative
            top_p=0.9,
            repetition_penalty=1.1,
            pad_token_id=tokenizer.eos_token_id,
        )

    # Keep only the newly generated part
    prompt_length = inputs["input_ids"].shape[-1]
    reply = tokenizer.decode(
        output_ids[0][prompt_length:], skip_special_tokens=True
    ).strip()

    print(f"Model: {reply}\n")
    messages.append({"role": "assistant", "content": reply})