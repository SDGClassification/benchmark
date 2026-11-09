# sdgBERT

sdgBERT (previously named "sdg-classification-bert") is a text classification
model for the SDGs, made by fine-tuning bert-base-uncased on the OSDG
Community Dataset (OSDG-CD) version 2023.10. It was developed as part of
academic research at Deakin University and is published on Hugging Face under
the MIT license.

The model supports SDGs 1 to 16 only and assigns one SDG per text. For the
benchmark evaluation, each text gets the SDG with the highest probability,
with no threshold. Because SDG 17 is never predicted, all SDG 17 texts are
classified as not addressing SDG 17. The model revision used is
520e28ca97f2882500d2dc14e34a668c8e3708ce; see [classify.py](classify.py).

Note: most benchmark texts come from the OSDG Community Dataset, which
sdgBERT was trained on. Some benchmark texts may therefore have been seen in
training.

Citation: Sadick, A.-M., Hasan, A. and Ahiaga-Dagbui, D.D. (2026), "Modeling
sustainability discourse in the construction industry: A deep-learning
approach". Journal of Construction Engineering and Management, 152(4).
https://doi.org/10.1061/JCEMD4.COENG-16205


Learn more: https://huggingface.co/sadickam/sdgBERT

## Evaluation

| SDG     |    n |   Accuracy (%) |   Precision (%) |   Recall (%) |   F1 Score |   TP |   FP |   TN |   FN |
|:--------|-----:|---------------:|----------------:|-------------:|-----------:|-----:|-----:|-----:|-----:|
| Average | 73.6 |           78.5 |            73.1 |         80.9 |       0.76 | 29.8 |  8.8 | 28.5 |  6.4 |
| 1       |   77 |           74.0 |            57.8 |         96.3 |       0.72 |   26 |   19 |   31 |    1 |
| 2       |   69 |           87.0 |            92.9 |         86.7 |       0.90 |   39 |    3 |   21 |    6 |
| 3       |   76 |           78.9 |            71.4 |         71.4 |       0.71 |   20 |    8 |   40 |    8 |
| 4       |   82 |           92.7 |            89.4 |         97.7 |       0.93 |   42 |    5 |   34 |    1 |
| 5       |   69 |           89.9 |            93.8 |         85.7 |       0.90 |   30 |    2 |   32 |    5 |
| 6       |   85 |           94.1 |            92.2 |         97.9 |       0.95 |   47 |    4 |   33 |    1 |
| 7       |  100 |           90.0 |            84.5 |         98.0 |       0.91 |   49 |    9 |   41 |    1 |
| 8       |   74 |           64.9 |            70.0 |         55.3 |       0.62 |   21 |    9 |   27 |   17 |
| 9       |   57 |           64.9 |            60.5 |         82.1 |       0.70 |   23 |   15 |   14 |    5 |
| 10      |   61 |           91.8 |            90.0 |         93.1 |       0.92 |   27 |    3 |   29 |    2 |
| 11      |   69 |           75.4 |            66.7 |         74.1 |       0.70 |   20 |   10 |   32 |    7 |
| 12      |   80 |           86.2 |            86.4 |         88.4 |       0.87 |   38 |    6 |   31 |    5 |
| 13      |   65 |           81.5 |            78.4 |         87.9 |       0.83 |   29 |    8 |   24 |    4 |
| 14      |   84 |           78.6 |            69.8 |         85.7 |       0.77 |   30 |   13 |   36 |    5 |
| 15      |   71 |           78.9 |            86.1 |         75.6 |       0.81 |   31 |    5 |   25 |   10 |
| 16      |   68 |           54.4 |            53.0 |        100.0 |       0.69 |   35 |   31 |    2 |    0 |
| 17      |   64 |           51.6 |             0.0 |          0.0 |       0.00 |    0 |    0 |   33 |   31 |

**Benchmarked on**: November 7, 2026

**Detailed benchmark results**: [results.csv](results.csv)