
# EvalForge

**An extensible framework for evaluating, benchmarking, and comparing large language models.**

EvalForge is an open-source Python project designed to make LLM evaluation more systematic, reproducible, and transparent.

## Project Goals

- Evaluate responses from different large language models.
- Support OpenAI and Anthropic Claude providers.
- Implement custom evaluation metrics.
- Compare model performance using consistent datasets.
- Support automated and judge-based evaluation.
- Produce structured JSON and Markdown reports.
- Track evaluation quality, latency, token usage, and estimated costs.

## Planned Evaluation Capabilities

1. Instruction Compliance Score
2. Response Consistency Score
3. Automated model comparison
4. LLM-as-a-judge evaluation
5. Judge calibration using human-scored examples
6. Performance and cost analysis

## Supported Providers

- OpenAI
- Anthropic Claude

## Installation

Clone the repository:

```bash
git clone https://github.com/musawandutu43-lab/evalforge.git
cd evalforge
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install EvalForge:

```bash
pip install -e ".[dev]"
```

## Configuration

API credentials will be configured through environment variables.

See `.env.example` for the required variable names.

Never commit API keys or other secrets to GitHub.

## Development Status

EvalForge is under active development.

## License

See the LICENSE file.
