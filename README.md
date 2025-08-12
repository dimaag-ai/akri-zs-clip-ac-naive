# Zero-Shot Defect Classification with CLIP

You will implement a simple defect classification pipeline using OpenAI's CLIP model
on the `hazelnut` subset of the MVTec-AD dataset (test split).

The goal is to classify images of hazelnuts into normal and defect categories.

## Your Tasks
1. Implement the `DefectClassificationSpec` class in `spec.py` (Pydantic model with config).
2. Implement `classify_defects()` in `clip_ac.py`:
   - Load test images
   - Encode with CLIP
   - Compare against prompts for normal vs defect-categories
   - Return predictions and ground truths
3. Commit your changes to this branch.
4. Run defect classification on the `hazelnut` subset and verify the results.
5. Merge this branch into `main`.

**All code edits must be made in this branch before merging.**


## References
- [CLIP](https://github.com/openai/CLIP)
- [MVTec-AD](https://www.mvtec.com/company/research/datasets/mvtec-ad)
- [Pydantic](https://docs.pydantic.dev/latest/)
- [CLIP-AC (WinCLIP)](https://arxiv.org/abs/2303.14814)
  - See section 4.1 in the WinCLIP paper for a 
    basic two-class design for anomaly classification.
  - Extend this to a defect classification problem for multiple defect classes for this task.
