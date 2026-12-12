"""Smoke tests: each example runs, and none is silently skipped."""
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from decision_tree_example import SimpleDecisionTree


def test_from_scratch_tree_predicts_training_pattern():
    X = [[180, 75], [165, 55], [175, 70], [160, 50],
         [185, 80], [170, 65], [190, 85], [155, 48]]
    y = [1, 0, 1, 0, 1, 0, 1, 0]
    tree = SimpleDecisionTree(max_depth=3)
    tree.fit(X, y)
    assert tree.predict([[182, 77], [162, 52], [178, 72]]) == [1, 0, 1]


def test_sklearn_iris_accuracy():
    pytest.importorskip("sklearn")
    from sklearn.datasets import load_iris
    from sklearn.model_selection import train_test_split
    from sklearn.tree import DecisionTreeClassifier

    X, y = load_iris(return_X_y=True)
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, random_state=42)
    clf = DecisionTreeClassifier(max_depth=3, random_state=42).fit(X_tr, y_tr)
    assert clf.score(X_te, y_te) >= 0.9


def test_script_runs_all_examples_without_skipping():
    out = subprocess.run(
        [sys.executable, str(ROOT / "decision_tree_example.py")],
        capture_output=True, text=True, timeout=120, check=True,
    ).stdout
    assert "scikit-learn is not installed" not in out, "Example 2 was skipped"
    assert "Accuracy:" in out
    assert "✗" not in out, "a rule-based test case failed"
