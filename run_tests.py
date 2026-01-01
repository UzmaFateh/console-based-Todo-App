#!/usr/bin/env python3
"""Test runner using Python's built-in unittest."""

import unittest
import sys
from importlib.util import module_from_spec, spec_from_file_location


def run_tests():
    """Discover and run all tests."""
    # Import test modules
    from tests.unit import test_task
    from tests.unit import test_todo_list
    from tests.integration import test_cli

    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    # Add tests from all modules
    suite.addTests(loader.loadTestsFromModule(test_task))
    suite.addTests(loader.loadTestsFromModule(test_todo_list))
    suite.addTests(loader.loadTestsFromModule(test_cli))

    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    sys.exit(run_tests())
