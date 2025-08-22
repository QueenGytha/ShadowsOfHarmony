import os
import re
import json

# Directory containing the lore markdown files
LORE_DIR = os.path.join(os.path.dirname(__file__), 'lore')
# Output path for the generated lorebook
OUTPUT_PATH = os.path.join(os.path.dirname(__file__), 'shadows_of_harmony_lorebook.json')

# Helper to parse markdown tables (for characters, orgs, etc.)
def parse_table_entries(md, group=None, group_desc=None, filename=None):
    entries = []
    table_row_re = re.compile(r"^\| ([^|]+)\| ([^|]+)\| ([^|]+)\|")
    lines = md.splitlines()
    for line in lines:
        row = table_row_re.match(line.strip())
        if row and row.group(1).strip() != "Character":
            name = row.group(1).strip()
            role = row.group(2).strip("—- ").strip()
            notes = row.group(3).strip("—- ").strip()
            content = f"{name}"
            if role:
                content += f" ({role})"
            if notes:
                content += f": {notes}"
            else:
                content += "."
            if group:
                content += f" [{group}]"
            if group_desc:
                content += f" {group_desc}"
            keywords = [name.lower()]
            if group:
                keywords.append(group.lower())
            # Add role as a keyword if present and not just a dash
            if role and role != '—':
                # Split roles on common delimiters (/, &, and, comma)
                for r in re.split(r'[\/,&]| and ', role):
                    r = r.strip().lower()
                    if r and r not in keywords:
                        keywords.append(r)
            comment = f"{filename.replace('.md','')}: {name}"
            entries.append({
                "key": keywords,
                "comment": comment,
                "content": content
            })
    return entries

# Helper to parse top-level headers and their content as entries (for locations, events, etc.)
def parse_header_entries(md, filename):
    entries = []
    for match in re.finditer(r'^(# [^\n]+)([\s\S]*?)(?=^# |\Z)', md, re.MULTILINE):
        header = match.group(1)
        content = match.group(2).strip()
        key = header.lstrip('#').strip()
        plain_content = re.sub(r'\|.*\|', '', content).strip()  # Remove any table lines
        plain_content = re.sub(r'^#+ ', '', plain_content, flags=re.MULTILINE).strip()  # Remove headers
        if plain_content:
            comment = f"{filename.replace('.md','')}: {key}"
            entries.append({
                'key': [key.lower()],
                'comment': comment,
                'content': f"{key}: {plain_content}"
            })
    # If no top-level headers, treat the whole file as one entry
    if not entries and md.strip():
        comment = filename.replace('.md','')
        entries.append({'key': [filename.replace('.md','').lower()], 'comment': comment, 'content': md.strip()})
    return entries

# Helper to parse subheader entries (for orgs, events, locations, etc.)
def parse_subheader_entries(md, filename):
    entries = []
    # Parse each ## subheader as a separate entry
    for match in re.finditer(r'^(##+)[ \t]*([^\n]+)[\n\r]+([\s\S]*?)(?=^##+ |\Z)', md, re.MULTILINE):
        header = match.group(2).strip()
        content = match.group(3).strip()
        # Look for a **Keywords:** line at the start of the content
        keywords = None
        content_lines = content.splitlines()
        orig_keywords = []
        if content_lines and content_lines[0].strip().lower().startswith('**keywords:**'):
            # Extract keywords from the line
            kw_line = content_lines[0].strip()[12:].strip()  # Remove '**Keywords:**'
            orig_keywords = [k.strip() for k in re.split(r',|;', kw_line) if k.strip()]
            # Remove the keywords line from content
            content = '\n'.join(content_lines[1:]).strip()
        # --- Custom logic for characters.md ---
        if filename == 'characters.md':
            # 1. Name split into words
            name_keywords = [w for w in re.split(r'\s+', header) if w]
            # 2. Archetype subcategory (e.g., 'Muscle (Street Samurai)' -> 'Street', 'Samurai')
            archetype_match = re.search(r'\*\*Archetype:\*\*\s*([^\n]*)', content)
            archetype_keywords = []
            if archetype_match:
                archetype_field = archetype_match.group(1).strip()
                if '(' in archetype_field and ')' in archetype_field:
                    subcat = archetype_field.split('(',1)[1].split(')',1)[0]
                    archetype_keywords = [w for w in re.split(r'\s+', subcat) if w]
            # 3. Extra keywords from original keywords line (not in name or archetype)
            extra_keywords = [k for k in orig_keywords if k not in name_keywords and k not in archetype_keywords]
            keywords = name_keywords + archetype_keywords + extra_keywords
        else:
            # For all other files, use the keywords property if present, else fallback to header
            if orig_keywords:
                keywords = orig_keywords
            else:
                keywords = [header.lower()]
        if content:
            comment = f"{filename.replace('.md','')}: {header}"
            entries.append({
                'key': keywords,
                'comment': comment,
                'content': f"{header}: {content}"
            })
    return entries

# Helper to parse markdown tables (for locations, orgs, etc.)
def parse_table_rows(md, filename):
    entries = []
    table_row_re = re.compile(r"^\| ([^|]+)\| ([^|]+)\|")
    in_table = False
    for line in md.splitlines():
        if line.strip().startswith('|'):
            in_table = True
        elif in_table and not line.strip():
            break  # End of table
        if in_table:
            row = table_row_re.match(line.strip())
            if row and row.group(1).strip() not in ["Location", "------------------------"]:
                name = row.group(1).strip()
                desc = row.group(2).strip()
                comment = f"{filename.replace('.md','')}: {name}"
                entries.append({
                    'key': [name.lower()],
                    'comment': comment,
                    'content': f"{name}: {desc}"
                })
    return entries

def make_entry(idx, entry):
    # Ensure '__newchat__' is in the key list for initial chat triggering
    keys = entry['key'][:]
    if '__newchat__' not in keys:
        keys.append('__newchat__')
    return {
        "key": keys,
        "keysecondary": [],
        "comment": entry.get('comment', ''),
        "content": entry.get('content', ''),
        "constant": False,
        "vectorized": False,
        "selective": True,
        "selectiveLogic": 0,
        "addMemo": True,
        "order": 100,
        "position": 1,  # After Char Defs
        "sticky": 10,   # Keep triggered entry in memory for 10 messages
        "disable": False,
        "excludeRecursion": False,
        "preventRecursion": False,
        "delayUntilRecursion": False,
        "probability": 100,
        "useProbability": True,
        "depth": 5,
        "group": "",
        "groupOverride": False,
        "groupWeight": 100,
        "scanDepth": None,
        "caseSensitive": False,
        "matchWholeWords": None,
        "useGroupScoring": False,
        "automationId": "",
        "role": None,
        "uid": idx,
        "displayIndex": idx
    }

def main():
    all_entries = []
    file_entry_counts = {}
    for fname in os.listdir(LORE_DIR):
        if not fname.endswith('.md'):
            continue
        path = os.path.join(LORE_DIR, fname)
        with open(path, encoding='utf-8') as f:
            md = f.read()
        file_entries = []
        # Use subheader parsing for characters.md (no more table logic)
        if fname == 'characters.md':
            subheader_entries = parse_subheader_entries(md, fname)
            if subheader_entries:
                file_entries.extend(subheader_entries)
            else:
                file_entries.extend(parse_header_entries(md, fname))
        elif fname == 'locations.md':
            # Parse both table and prose entries
            table_entries = parse_table_rows(md, fname)
            prose_entries = parse_subheader_entries(md, fname)
            # Merge: if a prose entry exists for a table location, append prose to table content
            table_dict = {e['key'][0]: e for e in table_entries}
            for entry in prose_entries:
                k = entry['key'][0]
                if k in table_dict:
                    table_dict[k]['content'] += '\n\n' + entry['content']
                else:
                    table_entries.append(entry)
            file_entries.extend(table_entries)
        else:
            # Prefer ## subheaders, fallback to #
            subheader_entries = parse_subheader_entries(md, fname)
            if subheader_entries:
                file_entries.extend(subheader_entries)
            else:
                file_entries.extend(parse_header_entries(md, fname))
        all_entries.extend(file_entries)
        file_entry_counts[fname] = len(file_entries)
    # Merge entries with the same key (concatenate content)
    merged = {}
    for e in all_entries:
        k = tuple(e['key']) if isinstance(e['key'], list) else (e['key'],)
        if k in merged:
            merged[k]['content'] += '\n\n' + e['content']
        else:
            merged[k] = e
    # Sort merged entries alphabetically by comment
    sorted_entries = sorted(merged.values(), key=lambda entry: entry.get('comment', '').lower())
    entries_dict = {str(idx): make_entry(idx, entry) for idx, entry in enumerate(sorted_entries)}
    lorebook = {"entries": entries_dict}
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, 'w', encoding='utf-8') as f:
        json.dump(lorebook, f, indent=2, ensure_ascii=False)
    for fname, count in file_entry_counts.items():
        print(f"{fname}: {count} entries parsed.")
    print(f"Wrote {len(entries_dict)} merged entries to {OUTPUT_PATH}")

if __name__ == '__main__':
    main()
