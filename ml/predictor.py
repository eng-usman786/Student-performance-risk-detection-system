"""
Loads the trained scikit-learn pipeline and exposes predict_grade_risk().
Never re-trains; just calls .predict() / .predict_proba() on raw feature dict.
"""
import os
import joblib
import pandas as pd

_BASE = os.path.dirname(__file__)
_MODEL_PATH   = os.path.join(_BASE, "student_grade_model.joblib")
_ENCODER_PATH = os.path.join(_BASE, "grade_label_encoder.joblib")
_COLS_PATH    = os.path.join(_BASE, "model_feature_columns.joblib")

_pipeline = None
_encoder  = None
_columns  = None
_load_error = None


def _load():
    global _pipeline, _encoder, _columns, _load_error
    try:
        _pipeline = joblib.load(_MODEL_PATH)
        _encoder  = joblib.load(_ENCODER_PATH)
        _columns  = joblib.load(_COLS_PATH)
    except Exception as exc:
        _load_error = str(exc)


_load()


def is_ready() -> bool:
    return _pipeline is not None


def load_error() -> str | None:
    return _load_error


def predict_grade_risk(feature_dict: dict) -> tuple[str, dict]:
    """
    Takes a flat dict of raw feature values (as strings/ints from the form),
    returns (label, {label: probability}) where label in {good, fair, poor}.
    """
    if not is_ready():
        raise RuntimeError(f"Model not loaded: {_load_error}")

    # ── numeric casting ───────────────────────────────────────────────────────
    int_fields = {"G1", "G2", "Medu", "Fedu", "studytime", "failures",
                  "absences", "famrel", "goout", "health", "traveltime",
                  "freetime", "Dalc", "Walc", "age"}
    processed = {}
    for k, v in feature_dict.items():
        if k in int_fields:
            # handle "1 - <2 hrs" style select values
            processed[k] = int(str(v).split(" ")[0])
        else:
            processed[k] = v

    # ── build DataFrame in expected column order ──────────────────────────────
    row = pd.DataFrame([processed], columns=_columns)

    pred_enc = _pipeline.predict(row)[0]
    label    = _encoder.inverse_transform([pred_enc])[0]

    proba    = _pipeline.predict_proba(row)[0]
    classes  = _encoder.inverse_transform(_pipeline.classes_)
    probs    = {cls: round(float(p), 4) for cls, p in zip(classes, proba)}

    return label, probs
