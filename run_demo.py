#!/usr/bin/env python3
"""Prepared demo for RAG-ANYTHING working edition.
For each question: checks the expected source is in the top-3 retrieved
and the expected keyword/fact appears in the composed answer.
Prints PASS/FAIL per question and a summary. No rigged keywords in the
questions themselves - they are written as a person would ask them.
"""
from rag import answer

CASES = [
    # (question, expected_source_substring, expected_keyword_in_answer, kind)
    ("What is the best way to visit White Island near Camiguin?",
     "camiguin-travel-notes.md", "boat", "text"),
    ("What should I keep in a go-bag for an emergency at home?",
     "home-safety-checklist.md", "flashlight", "text"),
    ("How can I make chicken adobo healthier?",
     "healthy-cooking-note.md", "skin", "text"),
    ("What time does the Lantern Dance Troupe perform and on which stage?",
     "festival_schedule.csv", "14:30", "table-only"),
    ("When does the Harbor Lights Choir perform?",
     "festival_schedule.csv", "16:00", "table-only"),
    ("Which month has the most rainfall?",
     "rainfall-chart.png", "July", "image-caption-only"),
    ("What shutter speed is suggested for freezing fast motion?",
     "camera-settings-cheat.png", "1/1000", "image-caption-only"),
    ("Where is the safe meeting point in the evacuation route diagram?",
     "evacuation-route.png", "community hall", "image-caption-only"),
]

def main():
    passed = 0
    for q, exp_src, exp_kw, kind in CASES:
        text, results = answer(q, top_k=3)
        sources = [d["source"] for _, d in results]
        src_ok = any(exp_src in s for s in sources)
        kw_ok = exp_kw.lower() in text.lower()
        ok = src_ok and kw_ok
        passed += ok
        print(f"[{'PASS' if ok else 'FAIL'}] ({kind}) {q}")
        print(f"       expected source containing '{exp_src}': {'found' if src_ok else 'NOT in top-3 ' + str(sources)}")
        print(f"       expected fact '{exp_kw}' in answer: {'found' if kw_ok else 'NOT found'}")
        print(f"       top sources: {sources}")
    print()
    print(f"Summary: {passed}/{len(CASES)} passed")
    return 0 if passed == len(CASES) else 1

if __name__ == "__main__":
    raise SystemExit(main())
