name: Bug report
description: Report a problem with the Code Quality Analyzer
title: "[Bug]: "
labels: ["bug"]
body:
  - type: textarea
    id: what-happened
    attributes:
      label: What happened?
      description: A clear description of the bug.
    validations:
      required: true
  - type: textarea
    id: reproduction
    attributes:
      label: Steps to reproduce
      description: How can we reproduce the issue?
      placeholder: |
        1. Run `code-quality-analyzer --path ...`
        2. ...
    validations:
      required: true
  - type: input
    id: version
    attributes:
      label: Analyzer version
      description: Output of `code-quality-analyzer --help` or `pip show code-quality-analyzer`
    validations:
      required: false
  - type: input
    id: python-version
    attributes:
      label: Python version
      placeholder: "3.11.4"
    validations:
      required: false
