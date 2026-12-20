![RGL AI Benchmark](docs/banner.svg)

# RGL AI Benchmark

[English](README.md) · [MIT](LICENSE) · [Validation](docs/VALIDATION.md)

Ewaluator odpowiedzi wzorcowych. Weryfikuje tożsamość modelu, wyniki liczbowe i JSON oraz czas zmierzony przez wykonawcę.

![Workflow](docs/flow.svg)

## Uruchomienie

Python 3.9+, biblioteka standardowa.

    git clone https://github.com/RGL-Ai-Lab/RGL-AI-Benchmark.git
    cd RGL-AI-Benchmark
    python3 benchmark.py examples/results.json

## Ograniczenia

Ewaluacja offline, bez uruchamiania modeli. Tożsamość modelu i czas dostarcza wykonawca. Osiem prostych zadań nie mierzy ogólnej inteligencji ani programowania. Brak wykonywania odpowiedzi modelu.

## Testy

    python3 -B -m unittest -v

[RGL Open Source](https://github.com/RGL-Ai-Lab) · [YouTube](https://www.youtube.com/channel/UCF1jxJh6JCfRQazdSQlh79g) · [Patronite](https://patronite.pl/retrogaminglab)

## Model Quality Toolkit

[Offline model response preflight / Walidacja odpowiedzi modeli](quality/README.md). Structural validation only; independent semantic review required.
