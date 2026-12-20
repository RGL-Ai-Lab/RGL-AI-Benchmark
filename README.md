![RGL AI Benchmark](docs/banner.svg)

# RGL AI Benchmark

[Polski](README.pl.md) · [MIT](LICENSE) · [Validation](docs/VALIDATION.md)

Fixed-answer evaluator derived from RGL's inference benchmark. Verifies requested vs actual model identity, strict numeric/JSON answers and measured latency supplied by the runner.

![Workflow](docs/flow.svg)

## Quick start

Python 3.9+; standard library.

    git clone https://github.com/RGL-Ai-Lab/RGL-AI-Benchmark.git
    cd RGL-AI-Benchmark
    python3 benchmark.py examples/results.json

## Scope and limitations

Offline scoring only, not a model runner. The caller supplies results and trustworthy model identity/timing. Eight basic tasks do not measure general intelligence or coding performance. Never execute generated text.

## Tests

    python3 -B -m unittest -v

[RGL Open Source](https://github.com/RGL-Ai-Lab) · [YouTube](https://www.youtube.com/channel/UCF1jxJh6JCfRQazdSQlh79g) · [Patronite](https://patronite.pl/retrogaminglab)

## Search Benchmark Toolkit

[Offline synthetic search benchmark](search/README.md) using ripgrep; independent of the model evaluator.

## Model Quality Toolkit

[Offline model response preflight / Walidacja odpowiedzi modeli](quality/README.md). Structural validation only; independent semantic review required.
