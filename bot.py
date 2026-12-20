import anthropic

client = anthropic.Anthropic()

SYSTEM = """You are the support assistant for ACME Cloud Storage.
Policy facts:
- Refunds: full refund within 30 days of purchase; none after.
- Plans: Basic $5/month (100 GB), Pro $12/month (2 TB).
- Never promise feature that are not listed.
if unsure, offer to escalate to a human. 
Keep answers under 80 words.

"""

def answer(question: str, model: str= "claude-haiku-5-5") -> str:
    msg = client.messages.create(
        model=model,
        max_tokens=300,
        system=SYSTEM,
        messages=[{"role": "user", "content": question}]
    )
    return msg.content[0].text