"""Classify the benchmark texts with sdgBERT and write predictions.csv.

Run from the repository root: python evaluations/sdgbert/classify.py
Needs torch, transformers and huggingface_hub.

sdgBERT picks one of SDGs 1-16 per text (softmax over 16 classes). Each text
gets its top SDG, with no threshold. SDG 17 is never predicted.
"""
import re
from pathlib import Path

import pandas as pd
import torch
from transformers import AutoModelForSequenceClassification, AutoTokenizer

MODEL = "sadickam/sdgBERT"
REVISION = "520e28ca97f2882500d2dc14e34a668c8e3708ce"
BATCH_SIZE = 32

df = pd.read_csv("benchmark.csv")
device = "cuda" if torch.cuda.is_available() else "cpu"
tokenizer = AutoTokenizer.from_pretrained(MODEL, revision=REVISION)
model = AutoModelForSequenceClassification.from_pretrained(MODEL, revision=REVISION).to(device).eval()
sdg_of = {i: int(re.sub(r"\D", "", label)) for i, label in model.config.id2label.items()}
assert sorted(sdg_of.values()) == list(range(1, 17))

texts = df["text"].drop_duplicates().tolist()
top = {}
with torch.no_grad():
    for start in range(0, len(texts), BATCH_SIZE):
        batch = texts[start : start + BATCH_SIZE]
        encoded = tokenizer(batch, truncation=True, max_length=512, padding=True, return_tensors="pt").to(device)
        index = model(**encoded).logits.argmax(dim=-1).tolist()
        top.update({text: sdg_of[i] for text, i in zip(batch, index)})

df["predicted_sdgs"] = df["text"].map(top).astype(str)
df[["id", "text", "predicted_sdgs"]].to_csv(Path(__file__).parent.joinpath("predictions.csv"), index=False)
print(f"Wrote predictions for {len(texts)} texts")
