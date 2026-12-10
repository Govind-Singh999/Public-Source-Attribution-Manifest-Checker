# Public Source Attribution Manifest Checker

**GOVIND AI LABS — Govind Singh Kushwah**

Validate fictional source attribution records for required origin, revision, usage and notice metadata; never certify legal reuse permission.

## Quick Start

Python 3.10+; standard library only. No external APIs.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Example and Verification

Input: `examples/input.json`. Expected output: `examples/output.json`. Invalid inputs exit 2. 10 local tests passed, including positive and malformed-input CLI checks. See `TEST_REPORT.txt`. GitHub Actions is configured but has not run remotely.

## Scope and Limitations

Offline educational utility for fictional data. Checks metadata presence and format only, not actual repository contents, license obligations, notice accuracy or legal clearance.

## Research Context and Attribution

- [ishandutta2007/Awesome-Resume-Parsing-Candidate-Screening](https://github.com/ishandutta2007/Awesome-Resume-Parsing-Candidate-Screening) — previously reported root license metadata: MIT; research reference only.
- [Ninjahire/awesome-recruiter-tools](https://github.com/Ninjahire/awesome-recruiter-tools) — previously reported root license metadata: not reported; research reference only.
- [makegov/awesome-procurement-data](https://github.com/makegov/awesome-procurement-data) — previously reported root license metadata: CC0-1.0; research reference only.

Independently written with AI assistance; no upstream source code, data, models or assets copied or bundled. Upstream licenses remain with their respective owners. Original contribution: MIT, as authorized by the repository owner.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
