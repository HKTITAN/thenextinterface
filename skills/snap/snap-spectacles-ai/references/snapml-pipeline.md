---
name: snap-spectacles-ai-snapml-pipeline
summary: SnapML — training a custom on-device model, exporting to Lens Studio, integrating it into a lens.
metadata:
  internal: true
---

# SnapML pipeline

## Concept

SnapML is Snap's framework for running custom ML models on-device inside a Lens. The model runs on the glasses' compute, processing the camera feed (or other input) at interactive rates. You train the model externally — typically in PyTorch or TensorFlow — and export to SnapML's runtime via a converter.

## How Snap provides it

The reference samples — `SnapML Starter`, `SnapML Chess Hints`, `SnapML Pool` in <https://github.com/specs-devs/samples> — show the full pipeline.

### High-level flow

1. **Train a model** in your usual framework (PyTorch, TensorFlow, ONNX).
2. **Convert** to SnapML's expected format (ONNX is commonly intermediate).
3. **Import** the converted model into Lens Studio as an asset.
4. **Wire input/output** in your lens script — feed camera frames in; read predictions out.
5. **Iterate** — model file changes, re-import, re-test.

### Model size and inference budget

On-device means real constraints:

- Model file size: prefer < 10 MB for fast load and reasonable storage.
- Inference time: target < 50 ms per frame for real-time use. Higher means dropped frames or per-N-frame inference.
- Memory: the model + intermediate tensors compete with other lens content.

If your model can't fit, options:

- Quantise (int8 / fp16) — significant size and speed wins, modest accuracy hit.
- Distill — train a smaller model that mimics a bigger one.
- Move to cloud — see [[snapml-on-device-vs-cloud]] and [[vision-models]].

### Input types

The camera feed is the most common SnapML input — both samples (chess, pool) operate on what the user is looking at. Other inputs (audio, scene data) are possible.

### Output types

Common shapes:

- **Classification:** one label per frame ("apple," "not apple").
- **Detection:** bounding boxes + classes.
- **Segmentation:** per-pixel mask.
- **Keypoints:** pose / landmark coordinates.

Your script reads the output tensor and acts on it.

### Drift / robustness

On-device models trained in lab conditions often degrade outdoors. Plan for:

- Different lighting (low light, high contrast).
- Camera blur from motion.
- Backgrounds the training data didn't see.

Test on-device in real conditions before claiming a model is reliable.

### Updating models

Updating means re-shipping the lens (the model is bundled). No OTA model updates without a lens update.

## The transferable pattern

On-device ML on wearables shares constraints:

- Model size matters more than on phones.
- Inference time competes with rendering for compute.
- Training data needs to reflect deployment conditions.

Same calculus on Brilliant Frame (much smaller models), Apple Vision Pro (Core ML, more headroom), Quest (also constrained).

## Apply to your app

- What's your model's size and inference time today? Will it fit on Spectacles?
- Has the model been tested in the lighting conditions where your lens will run?
- Do you have a plan for model updates — re-ship the lens, or move to cloud?

## See also

[[snapml-on-device-vs-cloud]] · [[vision-models]] · [[../snap-spectacles-design/references/performance-budget]]
