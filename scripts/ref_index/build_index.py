#!/usr/bin/env python3
"""Cross-book citation index builder.
Match co-cited references across multiple books to identify field consensus.
"""
import re, json
from collections import defaultdict
from difflib import SequenceMatcher

def extract_refs(text):
    """Extract APA-style references from text."""
    # Match author (year). title patterns
    pattern = r'([A-Z][a-z]+(?:,\s*[A-Z]\.?)?(?:\s*&\s*[A-Z][a-z]+(?:,\s*[A-Z]\.?)?)?)\s*\(\s*(\d{4})\s*\)'
    matches = re.findall(pattern, text)
    refs = []
    for author, year in matches:
        refs.append({
            'author': author.strip(),
            'year': int(year),
            'raw': f"{author} ({year})"
        })
    return refs

def title_similarity(t1, t2, n=15):
    """Compare first n words of two titles."""
    words1 = t1.split()[:n]
    words2 = t2.split()[:n]
    return SequenceMatcher(None, ' '.join(words1), ' '.join(words2)).ratio()

def match_refs(all_refs):
    """Match same author+year refs by title similarity."""
    by_key = defaultdict(list)
    for ref in all_refs:
        key = (ref['author'].split(',')[0].strip(), ref['year'])
        by_key[key].append(ref)

    matched = []
    for key, refs in by_key.items():
        if len(refs) >= 2:
            matched.append({
                'author': key[0],
                'year': key[1],
                'count': len(refs),
                'books': [r['book'] for r in refs]
            })
    return sorted(matched, key=lambda x: x['count'], reverse=True)

if __name__ == '__main__':
    print("Cross-book citation index builder")
    print("Usage: python build_index.py")
    print("Configure book paths in the script before running.")
