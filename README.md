# Local AI Assistant

A local voice assistant that runs in a terminal loop:

1. Records your voice from microphone
2. Transcribes speech to text using `faster-whisper`
3. Sends the text prompt to a local Ollama model (`gemma2:2b`)
4. Speaks the model response using macOS `say`

Entrypoint: `run.py`

---

## What This Project Does

This project provides a simple **speech → text → LLM → speech** pipeline.

- **Input**: Your spoken voice from mic
- **Brain**: Local LLM via Ollama (`gemma2:2b`)
- **Output**: Spoken response through system voice

Everything runs locally on your machine (except package installation steps).

---

## Project Structure

```text
local-ai-assistant/
├── run.py                       # Main app loop (start file)
├── audio_recorder.py            # Records microphone input to input.wav
├── audio_to_text_converter.py   # Whisper transcription
├── llm_query.py                 # Ollama API call (Gemma model)
├── text_to_audio.py             # Text-to-speech using macOS say
├── requirements.txt             # Python dependencies
└── README.md
```

---

## End-to-End Flow (How It Works)

`run.py` orchestrates all modules in an infinite loop until you say `exit`, `quit`, or `bye`.

### Step-by-step

1. `record_audio()` in `audio_recorder.py`
   - Waits for ENTER to start recording
   - Records microphone stream at `16kHz`, mono
   - Waits for ENTER to stop
   - Saves audio as `input.wav`

2. `convert_to_text(audio_file)` in `audio_to_text_converter.py`
   - Loads `WhisperModel("base", device="cpu", compute_type="int8")`
   - Transcribes `input.wav`
   - Concatenates all transcribed segments

3. `ask_llm(prompt)` in `llm_query.py`
   - Sends POST to `http://localhost:11434/api/generate`
   - Uses model: `gemma2:2b`
   - `stream=False` for full response in one payload

4. `speak(response)` in `text_to_audio.py`
   - Calls macOS command: `say "..."`
   - Speaks model output aloud

5. Loop repeats
   - Stops only when your transcribed text matches `exit`, `quit`, or `bye`

---

## Flow Graph (Mermaid)

```mermaid
flowchart TD
    A[Start: python run.py] --> B[Prompt user to speak]
    B --> C[Record mic audio]
    C --> D[Save as input.wav]
    D --> E[Transcribe with faster-whisper]
    E --> F{Exit keyword?}
    F -- Yes --> G[Print Goodbye and stop]
    F -- No --> H[Send prompt to Ollama API]
    H --> I[Gemma generates response]
    I --> J[Speak response using say]
    J --> B
```

---

## Ollama + Gemma Setup (Important)

This project expects Ollama to be running locally with the Gemma model available.

### 1) Install Ollama

Install from: [https://ollama.com](https://ollama.com)

### 2) Start Ollama server

Usually Ollama runs automatically after install. If needed:

```bash
ollama serve
```

### 3) Pull the Gemma model used by code

Your code currently calls:

- Model: `gemma2:2b`

Pull it once:

```bash
ollama pull gemma2:2b
```

### 4) Quick verification

```bash
ollama list
```

You should see `gemma2:2b` in the list.

### 5) If you want a different model

Change this line in `llm_query.py`:

```python
"model": "gemma2:2b"
```

Examples:

- `gemma2:9b` (higher quality, heavier)
- `llama3.2:3b` (alternative model)

---

## Python Setup

### 1) Create virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2) Install dependencies

```bash
pip install -r requirements.txt
```

> Note: `faster-whisper` uses CTranslate2 under the hood; first install may take longer.

---

## Run the Assistant

```bash
python run.py
```

Runtime usage:

1. Press ENTER to start recording
2. Speak your prompt
3. Press ENTER to stop recording
4. Wait for transcript + model response + spoken output
5. Say `exit`, `quit`, or `bye` to stop

---

## Dependencies Used by Code

- `sounddevice` - microphone audio capture
- `numpy` - audio buffer handling
- `scipy` - writing WAV (`scipy.io.wavfile.write`)
- `faster-whisper` - speech-to-text transcription
- `requests` - HTTP calls to Ollama
- macOS `say` command - text-to-speech output

---

## Current Platform Notes

- `text_to_audio.py` uses `say`, which is macOS-specific.
- For Linux/Windows, replace `say` command with platform-compatible TTS.
- `input.wav` is overwritten each loop iteration.

---

## Troubleshooting

### Ollama connection error

If you see connection/refused errors in `ask_llm`:

- Ensure `ollama serve` is running
- Confirm URL in code is `http://localhost:11434/api/generate`
- Check model exists via `ollama list`

### Model not found

Run:

```bash
ollama pull gemma2:2b
```

### No microphone input

- Check OS microphone permissions for terminal/Python
- Verify input device availability

### TTS not speaking

- Confirm `say` works in terminal: `say "hello"`

---

## Suggested Next Improvements

- Move config values (model name, sample rate, file paths) to environment variables
- Add streaming responses from Ollama for faster perceived latency
- Keep conversation history for context-aware replies
- Add proper package structure (`src/`) and tests
- Add cross-platform TTS backend

