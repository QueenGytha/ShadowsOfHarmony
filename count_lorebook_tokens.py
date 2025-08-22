import json

def count_tokens(text):
    # Simple token estimate: split on whitespace and punctuation
    import re
    return len(re.findall(r"\w+|[^\w\s]", text, re.UNICODE))

with open('shadows_of_harmony_lorebook.json', encoding='utf-8') as f:
    data = json.load(f)

total_tokens = 0
for entry in data['entries'].values():
    total_tokens += count_tokens(entry.get('content', ''))

print(f"Total tokens in all lorebook entries: {total_tokens}")