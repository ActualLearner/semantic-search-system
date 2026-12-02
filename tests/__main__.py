"""Run every test in one go:

    .venv/bin/python -m tests

Each test function raises an AssertionError if its check fails, so reaching the last
line means everything passed.
"""
from tests import test_hybrid, test_keyword_search, test_metrics, test_rerank, test_semantic_search, test_similarity

MODULES = [test_metrics, test_hybrid, test_similarity, test_keyword_search, test_semantic_search, test_rerank]

for module in MODULES:
    for name in dir(module):
        if name.startswith("test_"):
            getattr(module, name)()
    print("ok ", module.__name__)
print(f"all {len(MODULES)} test files passed")
