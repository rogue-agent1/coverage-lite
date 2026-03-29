from coverage_lite import CoverageTracker, _count_executable_lines
import os
lines = _count_executable_lines(os.path.abspath("coverage_lite.py"))
assert len(lines) > 10
cov = CoverageTracker()
assert cov.percentage() == 100  # no files tracked = 100%
print("Coverage tests passed")