#!/usr/bin/env python3
"""Simple code coverage tracker. Zero dependencies."""
import sys, os, ast

class CoverageTracker:
    def __init__(self):
        self.lines_hit = {}
        self.total_lines = {}
        self._original_trace = None

    def _trace(self, frame, event, arg):
        if event == "line":
            filename = frame.f_code.co_filename
            lineno = frame.f_lineno
            if filename in self.total_lines:
                self.lines_hit.setdefault(filename, set()).add(lineno)
        return self._trace

    def start(self, files=None):
        if files:
            for f in files:
                self.total_lines[os.path.abspath(f)] = _count_executable_lines(f)
        self._original_trace = sys.gettrace()
        sys.settrace(self._trace)

    def stop(self):
        sys.settrace(self._original_trace)

    def report(self):
        lines = []
        for filename, total in self.total_lines.items():
            hit = self.lines_hit.get(filename, set())
            executable = total
            covered = len(hit & executable) if isinstance(executable, set) else len(hit)
            total_n = len(executable) if isinstance(executable, set) else executable
            pct = (covered / total_n * 100) if total_n > 0 else 100
            name = os.path.basename(filename)
            lines.append(f"{name}: {covered}/{total_n} lines ({pct:.1f}%)")
        return "\n".join(lines)

    def percentage(self):
        total = sum(len(v) if isinstance(v, set) else v for v in self.total_lines.values())
        hit = sum(len(v) for v in self.lines_hit.values())
        return (hit / total * 100) if total > 0 else 100

def _count_executable_lines(filepath):
    with open(filepath) as f:
        tree = ast.parse(f.read())
    lines = set()
    for node in ast.walk(tree):
        if hasattr(node, "lineno"):
            lines.add(node.lineno)
    return lines

if __name__ == "__main__":
    # Demo
    cov = CoverageTracker()
    cov.total_lines[os.path.abspath(__file__)] = _count_executable_lines(__file__)
    cov.start()
    x = 1 + 1  # this line will be tracked
    cov.stop()
    print(cov.report())
