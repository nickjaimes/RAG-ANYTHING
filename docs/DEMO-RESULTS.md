# Demo Results — RAG-ANYTHING Working Edition

Real output of a real run on 2026-12-15 (JST), on this machine, with the sample library in this repository. Nothing here is invented: the text below is the program's own output, copied in full.

## Index build

```
Built index: 31 passages image=3, table=8, text=20 -> /home/hatch/workspace/multimodal-build/rag-anything/index.json
```

## Demo run: `python3 run_demo.py`

```
[PASS] (text) What is the best way to visit White Island near Camiguin?
       expected source containing 'camiguin-travel-notes.md': found
       expected fact 'boat' in answer: found
       top sources: ['camiguin-travel-notes.md', 'camiguin-travel-notes.md', 'rainfall-chart.png']
[PASS] (text) What should I keep in a go-bag for an emergency at home?
       expected source containing 'home-safety-checklist.md': found
       expected fact 'flashlight' in answer: found
       top sources: ['home-safety-checklist.md', 'home-safety-checklist.md', 'photo-gear-field-note.md']
[PASS] (text) How can I make chicken adobo healthier?
       expected source containing 'healthy-cooking-note.md': found
       expected fact 'skin' in answer: found
       top sources: ['healthy-cooking-note.md']
[PASS] (table-only) What time does the Lantern Dance Troupe perform and on which stage?
       expected source containing 'festival_schedule.csv': found
       expected fact '14:30' in answer: found
       top sources: ['data/festival_schedule.csv', 'data/festival_schedule.csv', 'data/festival_schedule.csv']
[PASS] (table-only) When does the Harbor Lights Choir perform?
       expected source containing 'festival_schedule.csv': found
       expected fact '16:00' in answer: found
       top sources: ['data/festival_schedule.csv', 'data/festival_schedule.csv']
[PASS] (image-caption-only) Which month has the most rainfall?
       expected source containing 'rainfall-chart.png': found
       expected fact 'July' in answer: found
       top sources: ['rainfall-chart.png', 'camiguin-travel-notes.md']
[PASS] (image-caption-only) What shutter speed is suggested for freezing fast motion?
       expected source containing 'camera-settings-cheat.png': found
       expected fact '1/1000' in answer: found
       top sources: ['camera-settings-cheat.png']
[PASS] (image-caption-only) Where is the safe meeting point in the evacuation route diagram?
       expected source containing 'evacuation-route.png': found
       expected fact 'community hall' in answer: found
       top sources: ['evacuation-route.png', 'home-safety-checklist.md', 'camera-settings-cheat.png']

Summary: 8/8 passed
```

## Sample CLI answer: `python3 rag.py "What time does the Lantern Dance Troupe perform and on which stage?"`

```
Question: What time does the Lantern Dance Troupe perform and on which stage?

Answer (composed from the best retrieved passages):
- "At 14:30, on the River Stage, Lantern Dance Troupe presents: Lantern dance performance."
- "At 10:30, on the Main Stage, Sunrise Folk Dancers presents: Traditional folk dance."
- "At 11:15, on the River Stage, The Saltwater Trio presents: Acoustic songs."

Sources:
- data/festival_schedule.csv [table] — Lantern Dance Troupe (14:30) (score 0.558)
- data/festival_schedule.csv [table] — Sunrise Folk Dancers (10:30) (score 0.110)
- data/festival_schedule.csv [table] — The Saltwater Trio (11:15) (score 0.036)
```

## How to read this

- 8 prepared questions: 3 ordinary text questions, 2 answerable only from the CSV table, 3 answerable only from an image caption/description.
- A question passes only if the expected source is in the top-3 retrieved passages AND the expected fact appears in the composed answer.
- Result of this run: **8/8 passed**.
