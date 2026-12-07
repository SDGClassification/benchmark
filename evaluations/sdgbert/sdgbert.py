from pathlib import Path
import pandas as pd
from evaluations.BaseClassifier import BaseClassifier

# sdgBERT runs locally with Hugging Face transformers, so the texts were
# classified with classify.py and stored in the predictions.csv file.

# Classify: python evaluations/sdgbert/classify.py
# (needs torch, transformers and huggingface_hub)

PREDICTIONS_DF = pd.read_csv(Path(__file__).parent.joinpath("predictions.csv"))
PREDICTIONS = {}
for row in PREDICTIONS_DF.itertuples():
    sdgs = [] if pd.isna(row.predicted_sdgs) else [int(x) for x in str(row.predicted_sdgs).split(", ")]
    # A text that appears for two SDGs must have the same prediction both times
    assert PREDICTIONS.setdefault(row.text, sdgs) == sdgs


class Classifier(BaseClassifier):
    name = Path(__file__).stem

    def predict_sdgs(self, text: str) -> list[int]:
        return PREDICTIONS[text]
