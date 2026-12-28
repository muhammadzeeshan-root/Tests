#!/usr/bin/env python3
"""Parse a PHPUnit JUnit log and print ONLY safe information.

The log lives in a private checkout on a PUBLIC runner, so its failure
messages and stack traces (which embed source code) must never be printed.
This script emits test identifiers, outcome counts and duration only, then
exits with the original test-run exit code.
"""
import sys
import xml.etree.ElementTree as ET

path, code = sys.argv[1], int(sys.argv[2])

counts = {"passed": 0, "failed": 0, "errored": 0, "skipped": 0}
failures = []

try:
    root = ET.parse(path).getroot()
except ET.ParseError:
    print("::error::results log could not be parsed (run the suite on the private repo for detail)")
    sys.exit(1 if code == 0 else code)

for testcase in root.iter("testcase"):
    cls = (testcase.get("class") or testcase.get("classname") or "?").rsplit("\\", 1)[-1]
    name = testcase.get("name") or "?"
    label = f"{cls}::{name}"

    if testcase.find("failure") is not None:
        counts["failed"] += 1
        failures.append(label)
    elif testcase.find("error") is not None:
        counts["errored"] += 1
        failures.append(label)
    elif testcase.find("skipped") is not None:
        counts["skipped"] += 1
    else:
        counts["passed"] += 1

total = sum(counts.values())
print(f"tests: {total} | passed: {counts['passed']} | failed: {counts['failed']} "
      f"| errored: {counts['errored']} | skipped: {counts['skipped']}")

if failures:
    print("failing cases (identifiers only; see the private repo for detail):")
    for label in failures:
        print(f"  - {label}")

sys.exit(code)
