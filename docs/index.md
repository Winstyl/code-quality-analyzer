# Documentation

- [Configuration](configuration.md) — all thresholds and how to tune them.
- [Architecture](../README.md#architecture) — package layout and data flow.

## How it works

The analyzer walks every `.py` file under `--path`, parses it with the standard
library `ast` module, and runs a set of independent **detectors**. Each detector
returns a list of `Issue` objects. A separate **duplicate detector** runs once
across all files. Finally, the chosen **report generators** render the result.

Because detection is AST-based, the tool never executes the code it inspects.
