# ARA 1734 — American Football Play Caller

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1734 logo">

> Down, distance, decision — think like the sideline.

## What it does

Down-and-distance intuition lab — local and private, no betting advice. It computes: conversion chance, field position, clock urgency, pass lean — plus an overall score, a recommendation and a menu of plays/notes.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Demo (offline, deterministic)

```console
$ ./bin/ara1734 demo
American Football Play Caller
Conversion chance: 63%
Field position: 68
Clock urgency: 47
Pass lean: 63%
Score: 68.7/100
Recommendation: Balanced call — play-action keeps both doors open
```

## Run it

```console
./bin/ara1734 serve        # http://127.0.0.1:17340
./bin/ara1734 call exemplo/down.json
./bin/ara1734 grafico assets/grafico.svg
./bin/ara1734 demo --lang en
make check
```

Local only: the server binds to `127.0.0.1:17340`. No network calls, no telemetry, no dependencies — Python standard library only. The web UI is fully trilingual (EN/PT/ES selector, preference saved in your browser, English by default).

## API

`GET /api/health` → `{"ok":true,"agente":"ara1734","porta":17340}` · `GET /api/demo` · `POST /api/call` with the example JSON.

## Tests

`make check` runs the test suite (including trilingual UI/README coverage), regenerates the chart and diffs it byte-for-byte, and runs the demo plus the main command on the bundled example.

## Privacy

Everything runs on your machine. Your data never leaves `127.0.0.1`; the only stored preference is the UI language in localStorage.

## Honest limits

A teaching heuristic, not a prediction and never betting advice. Real calls depend on personnel, weather and the defence shown. Demo data is fictional and fixed (reference date 2026-12-18); scores are transparent heuristics from the inputs you type, not measurements of real athletes or teams.

## License

MIT — Copyright (c) 2026 allyxzs. See [LICENSE](LICENSE).
