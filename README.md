# nil-contract-scanner
An automated Python tool to help flag common red flags in NIL contracts. 
# NIL Contract Red-Flag Scanner

An educational Python prototype that scans plain-text Name, Image, and Likeness (NIL) agreements for common contractual and compliance red flags.

## Features
- Flags potential **perpetual image rights**, **broad category exclusivity**, **strict confidentiality clauses** that may block compliance disclosure, **pay-for-play / performance language**, and **extended payment windows**.
- Prints the matching sentence excerpt alongside a short explanation of why a legal or compliance reviewer should examine it.

## How to Run Locally
1. Clone this repository to your computer.
2. Open a terminal or command prompt inside the `nil-contract-scanner` folder.
3. Run the scanner against the sample contract:
   - Windows: `py analyzer.py` (or `python analyzer.py`)
   - macOS / Linux: `python3 analyzer.py`

## Limitations & Disclaimer
- **Not legal advice:** This project performs basic keyword/pattern matching for educational and portfolio purposes only and is not a substitute for an attorney or athletic compliance officer.
- **Pattern limits:** Simple pattern matching can miss nuances, exceptions, negations (such as clauses stating a right is *not* perpetual), or jurisdiction-specific rules.

## Planned Improvements
- Add exception detection (for example, clauses allowing disclosure to university compliance staff).
- Add unit tests and exportable summary reports (such as Markdown or JSON).
