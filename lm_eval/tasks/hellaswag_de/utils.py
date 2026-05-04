import re
import datasets

def process_docs(dataset: datasets.Dataset) -> datasets.Dataset:
    def _process_doc(doc):
        out_doc = {
            "query": doc["activity_label"] + ": " + doc['ctx'],
            "choices": doc["endings"],
            "gold": int(doc["label"]),
        }
        return out_doc

    return dataset.map(_process_doc)
