# Performance Review Agent

A simple CLI agent to generate performance self-reviews from markdown notes.

## Setup

1. **Install Dependencies**:
   ```bash
   pip3 install -r requirements.txt
   ```

2. **Configure API Key**:
   Open `.env` and paste your OpenAI API Key:
   ```
   OPENAI_API_KEY=sk-...
   ```

3. **Add Notes**:
   Place your performance notes (markdown or text) in the `data/` directory.
   (A sample `achievements.md` is already there).

## Usage

Generate a review draft:
```bash
python3 -m src.main
```

The output will be saved to `draft_review.md` and printed to the console.
