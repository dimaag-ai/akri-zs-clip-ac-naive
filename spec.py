"""
Spec containing the configuration for the defect classification task
"""
from pydantic import BaseModel


class DefectClassificationSpec(BaseModel):
    """
    Configuration for defect classification.

    Attributes:
        class_names: List[str]; The list of class names (normal, defect categories).
        prompts: List[str]; The list of prompts corresponding to the class names.
        model_name (str): Name of the CLIP model variant to use.
    """
    # TODO: Define attributes here with appropriate types and default values if any.
    pass
