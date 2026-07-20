# Code Quality Report

**Target:** `/data/data/com.termux/files/home/code-quality-analyzer/examples/bad_project`  
**Files analyzed:** 1  
**Scan time:** 0.009s

**Summary:** 7 info, 13 warning, 1 error

| Severity | Rule | Path | Line | Message |
| --- | --- | --- | --- | --- |
| warning | too-many-parameters | `/data/data/com.termux/files/home/code-quality-analyzer/examples/bad_project/sample_module.py` | 12 | Function 'do_everything' has 6 parameters (max 5) |
| info | todo-marker | `/data/data/com.termux/files/home/code-quality-analyzer/examples/bad_project/sample_module.py` | 13 | Development marker found: TODO |
| warning | unused-import | `/data/data/com.termux/files/home/code-quality-analyzer/examples/bad_project/sample_module.py` | 1 | Import 'json' is never used |
| warning | unused-import | `/data/data/com.termux/files/home/code-quality-analyzer/examples/bad_project/sample_module.py` | 1 | Import 'os' is never used |
| warning | unused-import | `/data/data/com.termux/files/home/code-quality-analyzer/examples/bad_project/sample_module.py` | 1 | Import 'sys' is never used |
| error | bare-except | `/data/data/com.termux/files/home/code-quality-analyzer/examples/bad_project/sample_module.py` | 21 | Bare 'except:' clause catches all exceptions |
| warning | empty-except | `/data/data/com.termux/files/home/code-quality-analyzer/examples/bad_project/sample_module.py` | 21 | Empty except handler swallows an exception |
| info | missing-docstring | `/data/data/com.termux/files/home/code-quality-analyzer/examples/bad_project/sample_module.py` | 12 | Functiondef 'do_everything' is missing a docstring |
| info | missing-docstring | `/data/data/com.termux/files/home/code-quality-analyzer/examples/bad_project/sample_module.py` | 30 | Classdef 'BigClass' is missing a docstring |
| info | missing-docstring | `/data/data/com.termux/files/home/code-quality-analyzer/examples/bad_project/sample_module.py` | 59 | Functiondef 'duplicate_block' is missing a docstring |
| info | missing-docstring | `/data/data/com.termux/files/home/code-quality-analyzer/examples/bad_project/sample_module.py` | 69 | Functiondef 'duplicate_block_copy' is missing a docstring |
| info | missing-docstring | `/data/data/com.termux/files/home/code-quality-analyzer/examples/bad_project/sample_module.py` | 79 | Functiondef 'compute' is missing a docstring |
| info | missing-docstring | `/data/data/com.termux/files/home/code-quality-analyzer/examples/bad_project/sample_module.py` | 31 | Functiondef '__init__' is missing a docstring |
| warning | duplicate-code | `/data/data/com.termux/files/home/code-quality-analyzer/examples/bad_project/sample_module.py` | 60 | Duplicate block of 6 lines (seen 2 times) |
| warning | duplicate-code | `/data/data/com.termux/files/home/code-quality-analyzer/examples/bad_project/sample_module.py` | 70 | Duplicate block of 6 lines (seen 2 times) |
| warning | duplicate-code | `/data/data/com.termux/files/home/code-quality-analyzer/examples/bad_project/sample_module.py` | 61 | Duplicate block of 6 lines (seen 2 times) |
| warning | duplicate-code | `/data/data/com.termux/files/home/code-quality-analyzer/examples/bad_project/sample_module.py` | 71 | Duplicate block of 6 lines (seen 2 times) |
| warning | duplicate-code | `/data/data/com.termux/files/home/code-quality-analyzer/examples/bad_project/sample_module.py` | 62 | Duplicate block of 6 lines (seen 2 times) |
| warning | duplicate-code | `/data/data/com.termux/files/home/code-quality-analyzer/examples/bad_project/sample_module.py` | 72 | Duplicate block of 6 lines (seen 2 times) |
| warning | duplicate-code | `/data/data/com.termux/files/home/code-quality-analyzer/examples/bad_project/sample_module.py` | 63 | Duplicate block of 6 lines (seen 2 times) |
| warning | duplicate-code | `/data/data/com.termux/files/home/code-quality-analyzer/examples/bad_project/sample_module.py` | 73 | Duplicate block of 6 lines (seen 2 times) |