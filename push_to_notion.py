#!/usr/bin/env python3
"""Push eJPT markdown notes to Notion under the eJPT parent page."""

import json
import re
import sys
import time
import urllib.request
import urllib.error

TOKEN = "YOUR_NOTION_API_TOKEN_HERE"  # Set via env: export NOTION_TOKEN=... or replace this
PARENT_ID = "332a7ea8-0e9c-805a-93a0-d86e18c413a0"
HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "Notion-Version": "2022-06-28",
    "Content-Type": "application/json",
}
PROCESSED_DIR = "/home/kali/Desktop/Transcription/Transcript/processed"

FILES = [
    ("01-target-scoping.md",          "Target Scoping"),
    ("02-active-vs-passive-recon.md", "Active vs. Passive Reconnaissance"),
    ("03-website-recon.md",           "Website Reconnaissance & Footprinting"),
    ("04-whois-enumeration.md",       "WHOIS Enumeration"),
    ("05-netcraft.md",                "Website Footprinting with Netcraft"),
    ("06-dns-recon.md",               "DNS Reconnaissance"),
    ("07-waf-detection-wafw00f.md",   "WAF Detection with wafw00f"),
    ("08-subdomain-enumeration.md",   "Subdomain Enumeration with Sublist3r"),
    ("09-google-dorks.md",            "Google Dorks (Google Hacking)"),
]


def api(method, path, body=None):
    url = f"https://api.notion.com/v1{path}"
    data = json.dumps(body).encode() if body else None
    req = urllib.request.Request(url, data=data, headers=HEADERS, method=method)
    try:
        with urllib.request.urlopen(req) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        err = e.read().decode()
        print(f"  HTTP {e.code}: {err[:300]}")
        return None


def rich(text):
    """Convert inline markdown to Notion rich_text array."""
    # Split on code spans, bold, italic
    result = []
    parts = re.split(r'(`[^`]+`|\*\*[^*]+\*\*|__[^_]+__)', text)
    for part in parts:
        if part.startswith('`') and part.endswith('`'):
            result.append({"type": "text", "text": {"content": part[1:-1]},
                           "annotations": {"code": True}})
        elif (part.startswith('**') and part.endswith('**')) or \
             (part.startswith('__') and part.endswith('__')):
            result.append({"type": "text", "text": {"content": part[2:-2]},
                           "annotations": {"bold": True}})
        elif part:
            result.append({"type": "text", "text": {"content": part}})
    return result if result else [{"type": "text", "text": {"content": text}}]


def md_to_blocks(md):
    """Convert markdown string to Notion blocks list."""
    blocks = []
    lines = md.split('\n')
    i = 0

    while i < len(lines):
        line = lines[i]

        # Headings
        if line.startswith('### '):
            blocks.append({"object": "block", "type": "heading_3",
                           "heading_3": {"rich_text": rich(line[4:])}})
        elif line.startswith('## '):
            blocks.append({"object": "block", "type": "heading_2",
                           "heading_2": {"rich_text": rich(line[3:])}})
        elif line.startswith('# '):
            # Skip top-level title (it's the page title)
            pass

        # Code blocks
        elif line.startswith('```'):
            lang = line[3:].strip() or "plain text"
            code_lines = []
            i += 1
            while i < len(lines) and not lines[i].startswith('```'):
                code_lines.append(lines[i])
                i += 1
            blocks.append({"object": "block", "type": "code",
                           "code": {"language": lang if lang in [
                               "bash","python","javascript","typescript",
                               "json","html","css","plain text","shell"] else "plain text",
                               "rich_text": [{"type": "text",
                                              "text": {"content": '\n'.join(code_lines)}}]}})

        # Horizontal rule
        elif line.strip() == '---':
            blocks.append({"object": "block", "type": "divider", "divider": {}})

        # Bullet list
        elif line.startswith('- ') or line.startswith('* '):
            content = line[2:]
            # Strip markdown link artifacts
            content = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', content)
            blocks.append({"object": "block", "type": "bulleted_list_item",
                           "bulleted_list_item": {"rich_text": rich(content)}})

        # Numbered list
        elif re.match(r'^\d+\. ', line):
            content = re.sub(r'^\d+\. ', '', line)
            blocks.append({"object": "block", "type": "numbered_list_item",
                           "numbered_list_item": {"rich_text": rich(content)}})

        # Table rows — collect all rows together
        elif line.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                if not re.match(r'^\|[-| :]+\|$', lines[i]):  # skip separator
                    cells = [c.strip() for c in lines[i].split('|')[1:-1]]
                    rows.append(cells)
                i += 1
            if rows:
                max_cols = max(len(r) for r in rows)
                table_block = {
                    "object": "block",
                    "type": "table",
                    "table": {
                        "table_width": max_cols,
                        "has_column_header": True,
                        "has_row_header": False,
                        "children": []
                    }
                }
                for row in rows:
                    padded = row + [''] * (max_cols - len(row))
                    table_block["table"]["children"].append({
                        "object": "block",
                        "type": "table_row",
                        "table_row": {
                            "cells": [[{"type": "text", "text": {"content": c}}]
                                      for c in padded]
                        }
                    })
                blocks.append(table_block)
            continue

        # Bold line as callout/paragraph
        elif line.startswith('**') and line.endswith('**') and len(line) > 4:
            blocks.append({"object": "block", "type": "paragraph",
                           "paragraph": {"rich_text": rich(line)}})

        # Non-empty paragraph
        elif line.strip():
            # Strip markdown links
            clean = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', line)
            blocks.append({"object": "block", "type": "paragraph",
                           "paragraph": {"rich_text": rich(clean)}})

        i += 1

    return blocks


def create_page(title, blocks):
    """Create a Notion page under the eJPT parent."""
    # Notion limits 100 children per create request
    first_batch = blocks[:100]
    body = {
        "parent": {"type": "page_id", "page_id": PARENT_ID},
        "properties": {
            "title": {"title": [{"type": "text", "text": {"content": title}}]}
        },
        "children": first_batch,
    }
    result = api("POST", "/pages", body)
    if not result:
        return None
    page_id = result["id"]

    # Append remaining blocks in batches of 100
    remaining = blocks[100:]
    while remaining:
        batch = remaining[:100]
        remaining = remaining[100:]
        append_body = {"children": batch}
        api("PATCH", f"/blocks/{page_id}/children", append_body)
        time.sleep(0.4)

    return page_id


def main():
    print(f"Pushing {len(FILES)} notes to Notion parent: eJPT ({PARENT_ID})\n")
    success = 0

    for filename, title in FILES:
        path = f"{PROCESSED_DIR}/{filename}"
        try:
            with open(path) as f:
                md = f.read()
        except FileNotFoundError:
            print(f"  SKIP {filename} — file not found")
            continue

        print(f"[{success+1}/{len(FILES)}] {title}...")
        blocks = md_to_blocks(md)
        page_id = create_page(title, blocks)

        if page_id:
            print(f"  ✓ Created: https://notion.so/{page_id.replace('-','')}")
            success += 1
        else:
            print(f"  ✗ Failed")

        time.sleep(0.4)  # stay under rate limit

    print(f"\nDone: {success}/{len(FILES)} pages created.")


if __name__ == "__main__":
    main()
