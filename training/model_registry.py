# -*- coding: utf-8 -*-
"""
Registry of models to fine-tune / compare for AdaptEval.

Each entry maps a short_name (used for folder names, CLI args, dashboard
labels) to the HuggingFace model id and any model-specific training
overrides (e.g. smaller models can sometimes use a larger batch size).
"""

MODEL_REGISTRY = {
    "xlmr": {
        "hf_id": "xlm-roberta-base",
        "display_name": "XLM-RoBERTa-base",
        "params_millions": 270,
        "batch_size": 8,
        "grad_accum": 2,
        "epochs": 6,
        "lr": 2e-5,
    },
    "mbert": {
        "hf_id": "bert-base-multilingual-cased",
        "display_name": "mBERT (multilingual-cased)",
        "params_millions": 178,
        "batch_size": 8,
        "grad_accum": 2,
        "epochs": 6,
        "lr": 2e-5,
    },
    "indicbert": {
    "hf_id": "ai4bharat/indic-bert",
    "display_name": "IndicBERT (AI4Bharat)",
    "params_millions": 33,
    "batch_size": 16,
    "grad_accum": 1,
    "epochs": 8,
    "lr": 3e-5,
    "tokenizer_kwargs": {"keep_accents": True},
    "model_kwargs": {"use_safetensors": True},
    },
    "muril": {
    "hf_id": "google/muril-base-cased",
    "display_name": "MuRIL-base-cased (Google)",
    "params_millions": 236,
    "batch_size": 8,
    "grad_accum": 2,
    "epochs": 6,
    "lr": 2e-5,
    "model_kwargs": {"use_safetensors": True},
    },
}


def get_model_config(short_name):
    if short_name not in MODEL_REGISTRY:
        valid = ", ".join(MODEL_REGISTRY.keys())
        raise ValueError(f"Unknown model short_name '{short_name}'. Valid options: {valid}")
    return MODEL_REGISTRY[short_name]
