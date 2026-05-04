from functools import partial


SUBJECTS = [
    "abstract_algebra",
    "anatomy",
    "astronomy",
    "business_ethics",
    "clinical_knowledge",
    "college_biology",
    "college_chemistry",
    "college_computer_science",
    "college_mathematics",
    "college_medicine",
    "college_physics",
    "computer_security",
    "conceptual_physics",
    "econometrics",
    "electrical_engineering",
    "elementary_mathematics",
    "formal_logic",
    "global_facts",
    "high_school_biology",
    "high_school_chemistry",
    "high_school_computer_science",
    "high_school_european_history",
    "high_school_geography",
    "high_school_government_and_politics",
    "high_school_macroeconomics",
    "high_school_mathematics",
    "high_school_microeconomics",
    "high_school_physics",
    "high_school_psychology",
    "high_school_statistics",
    "high_school_us_history",
    "high_school_world_history",
    "human_aging",
    "human_sexuality",
    "international_law",
    "jurisprudence",
    "logical_fallacies",
    "machine_learning",
    "management",
    "marketing",
    "medical_genetics",
    "miscellaneous",
    "moral_disputes",
    "moral_scenarios",
    "nutrition",
    "philosophy",
    "prehistory",
    "professional_accounting",
    "professional_law",
    "professional_medicine",
    "professional_psychology",
    "public_relations",
    "security_studies",
    "sociology",
    "us_foreign_policy",
    "virology",
    "world_religions",
]

LETTER_TO_INDEX = {"A": 0, "B": 1, "C": 2, "D": 3}

def _add_choices_fields(doc):
    """
    Take the four MC options from Global-MMLU and pack them into a `choices` list.
    Assumes columns are named option_a ... option_d.
    """
    return {
        **doc,
        "choices": [
            doc.get("option_a", ""),
            doc.get("option_b", ""),
            doc.get("option_c", ""),
            doc.get("option_d", ""),
        ],
        "target": LETTER_TO_INDEX[doc["answer"]]
        # you can keep `answer` as-is (A/B/C/D), lm-eval can use that directly
    }

def process_docs(dataset, subject):
    """
    1. Filter to a single subject.
    2. Add a `choices` column built from option_a ... option_d.
    """
    # filter by subject first
    filtered = dataset.filter(lambda x: x["subject"] == subject)
    # then add choices column
    with_choices = filtered.map(_add_choices_fields)
    return with_choices

#def process_docs(dataset, subject):
#    return dataset.filter(lambda x: x["subject"] == subject)


process_functions = {
    f"process_{subject}": partial(process_docs, subject=subject) for subject in SUBJECTS
}

globals().update(process_functions)
