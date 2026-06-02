# Lecture Quality Analyzer (Iteration 2)

A Python based lecture analysis tool that evaluates the quality of a lecture using speech recognition, transcript analytics, rule based scoring, and local AI feedback.
The system transcribes lecture audio using Faster Whisper, extracts educational metrics such as speaking pace, pauses, examples, definitions, and filler words, generates quality scores, and produces feedback using a local Ollama powered LLM.

## Features

* Audio transcription using Faster Whisper
* Pause detection
* Speaking pace (WPM) analysis
* Keyword extraction
* Filler word detection
* Example and definition detection
* Rule based lecture scoring
* AI generated lecture review using Ollama
* CSV based result storage
* Basic visualization of lecture scores

## Requirements

* Python 3.10+
* FFmpeg
* Ollama
* Faster Whisper
* Pandas
* Matplotlib

Install dependencies:

```bash
pip install faster-whisper pandas matplotlib ollama
```

Install Ollama and pull a model:

```bash
ollama pull gemma3
```

Start Ollama:

```bash
ollama serve
```

## Input Audio

This project does not include any lecture audio.

You must provide your own audio file named: test1.wav
and place it in the project root directory

You may replace `test1.wav` with any lecture recording, podcast, presentation, or educational audio by updating the filename inside `main.py`.

