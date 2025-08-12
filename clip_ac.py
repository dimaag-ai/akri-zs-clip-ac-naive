"""
Zero-shot defect classification using CLIP
"""

import clip
import torch
from PIL import Image
from pathlib import Path
from typing import List, Tuple
from spec import DefectClassificationSpec

def classify_defects(spec: DefectClassificationSpec, test_dir: Path) -> Tuple[List[int], List[int]]:
    """
    Zero-shot defect classification using CLIP.

    Args:
        spec: Pydantic spec containing prompts and model name.
        test_dir: Path to the test dataset root. Must have 'good' and 'defective' subfolders.

    Returns:
        y_true: list of ground-truth labels (0 = good, 1 = defective)
        y_pred: list of predicted labels (0 = good, 1 = defective)
    """
    # Load model
    device = "cuda" if torch.cuda.is_available() else "cpu"
    model, preprocess = clip.load(spec.model_name, device=device)

    # TODO: Load images and labels from test_dir
    # TODO: Encode text prompts for normal and defective
    # TODO: Compare image features to text features, choose predicted label
    # TODO: Return lists y_true and y_pred
    raise NotImplementedError("Classification logic not implemented yet.")
