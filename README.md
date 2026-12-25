# Spam Detector

A small Python spam detector that uses weighted, case-insensitive phrase matching.

## Features

- Weighted spam indicators
- Whole-word and whole-phrase matching
- Interactive, direct-message, and text-file modes
- Configurable spam threshold
- Unit tests using the standard library

## Requirements

- Python 3.9 or newer

## Usage

Run interactively:

```powershell
python Spam_Detector.py
```

Analyze one message:

```powershell
python Spam_Detector.py --message "Free prize, act now!"
```

Analyze a UTF-8 text file:

```powershell
python Spam_Detector.py --file message.txt
```

Choose a custom threshold:

```powershell
python Spam_Detector.py --threshold 5 --message "Free cash prize!"
```

## Scoring

Each matching indicator contributes its configured weight. A message is:

- **Spam** when the score meets or exceeds the threshold.
- **Possibly spam** when the score is above zero but below the threshold.
- **Not spam** when the score is zero.

This is a learning project and a simple rule-based classifier, not a production spam-filtering solution.

