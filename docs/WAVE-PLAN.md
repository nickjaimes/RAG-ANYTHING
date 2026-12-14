# Wave Plan — RAG-ANYTHING and the wider multimodal program

## Wave 1 — this repository: COMPLETE

RAG-ANYTHING is a working, small-scale multimodal RAG:

- One TF-IDF index over text passages, CSV table rows, and image captions/descriptions, each tagged by modality.
- Extractive answers that quote retrieved passages with file + modality citations.
- A prepared demo of 8 questions (text, table-only, and image-caption-only) — **8/8 passed** in the run recorded in `docs/DEMO-RESULTS.md` on 2026-12-15.
- Pure Python standard library for the engine; Pillow only for generating the sample images.

## Next steps for this repository (not yet done — no claim made)

1. **Embedding-based retrieval** alongside or instead of TF-IDF, so questions phrased in different words still find the right passage. Must stay free/open-source and light enough for a CPU-only machine.
2. **More modalities:** equations as text, audio transcripts, and PDF ingestion.
3. **A vision step for images** (a small free/open-source captioning model), so images no longer depend only on hand-written captions.
4. **Larger library test:** hundreds of passages, with the demo expanded to match.
5. **Optional generative answer step** using a free/open-source local model, clearly separated from the extractive citations.

## Waves 2–3 of the wider program

Waves 2 and 3 cover the **other multimodal foundation repositories** in the fleet — each gets the same treatment as this one: a small, honestly labelled, working edition with a real run behind every claim, built with free/open-source tools only. Their status lives in their own repositories; nothing about them is claimed here.
