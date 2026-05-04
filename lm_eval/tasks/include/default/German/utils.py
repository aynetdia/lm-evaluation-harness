from functools import partial


CATEGORIES = [
    "Applied Science",
    "Arts & Humanities",
    "Business & Commerce",
    "Driving License",
    "General knowledge",
    "Health oriented education",
    "Marine License",
    "Medical License",
    "Professional certification",
    "STEM",
    "Social Science",
]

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
    }

def process_docs(dataset, category):
    """
    1. Filter to a single subject.
    2. Add a `choices` column built from option_a ... option_d.
    """
    # filter by subject first
    filtered = dataset.filter(lambda x: x["domain"] == category)
    # then add choices column
    with_choices = filtered.map(_add_choices_fields)
    return with_choices

#def process_docs(dataset, category):
#    return dataset.filter(lambda x: x["domain"] == category)


process_functions = {
    f"process_{category.lower().replace(' & ', '_').replace(' ', '_')}": partial(
        process_docs, category=category
    )
    for category in CATEGORIES
}

globals().update(process_functions)
