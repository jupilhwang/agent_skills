---
name: generateMusic
description: "Generates music from text prompts with the ACE-Step1.5-MLX model on Apple Silicon, producing MP3 files from descriptions of genre, mood, instruments, and tempo. Use when the user asks to generate, compose, or create music or a song from a text description."
---

# generateMusic

Generate music from text descriptions using the ACE-Step1.5-MLX model (3.5B parameter flow-matching music generation) on Apple Silicon.

## Contents

- When to Use — trigger situations
- Prerequisites — environment and model setup
- Usage — running generate_music.py with prompts
- Model Details — ACE-Step1.5-MLX characteristics
- Troubleshooting — common errors and fixes

## When to Use

- User requests music generation, song creation, or audio composition
- User asks to "generate music", "create a song", "make a beat", or similar
- Need background music, soundtracks, or instrumental tracks from text descriptions

## Prerequisites

- macOS with Apple Silicon (M1/M2/M3/M4)
- Python 3.14+ (`/opt/homebrew/bin/python3.14`)
- `uv` package manager
- `ffmpeg` installed (`brew install ffmpeg`)
- Model files at `/Users/jhwang/.omlx/models/mlx-community/ACE-Step1.5-MLX`

## Usage

### First-time Setup

```bash
cd /Users/jhwang/.config/opencode/skills/generateMusic
uv sync
```

### Generate Music

```bash
uv run python generate_music.py --prompt "simple piano melody" --output /tmp/my-song.mp3 --duration 30
```

### Command-Line Arguments

| Argument | Required | Default | Description |
|----------|----------|---------|-------------|
| `--prompt` | Yes | — | Text description of music (genre, mood, instruments, tempo) |
| `--output` | No | `/tmp/ace-step-output_TIMESTAMP.mp3` | Output MP3 file path |
| `--duration` | No | `30` | Duration in seconds |

### Prompt Tips

Use descriptive tags for best results:

- **Genre**: `pop`, `rock`, `electronic`, `hip-hop`, `jazz`, `classical`, `lo-fi`, `ambient`
- **Mood**: `happy`, `sad`, `energetic`, `chill`, `dark`, `epic`, `romantic`
- **Instruments**: `piano`, `guitar`, `drums`, `bass`, `synth`, `strings`, `violin`
- **Technical**: `120 BPM`, `minor key`, `4/4 time`

**Example prompts:**

- `"upbeat electronic dance music with energetic synthesizers, 128 BPM"`
- `"sad acoustic guitar ballad, slow tempo, emotional"`
- `"lo-fi hip hop, chill beats, rainy day atmosphere"`
- `"epic orchestral soundtrack, cinematic, powerful brass"`

### Output

- Prints the MP3 file path to stdout on success
- Errors are printed to stderr
- Exit code 0 on success, 1 on failure

## Model Details

- **Model**: ACE-Step1.5-MLX (turbo variant)
- **Parameters**: 3.5B
- **Architecture**: Flow-matching diffusion with LM planner
- **Sample Rate**: 48000 Hz (stereo)
- **License**: Apache 2.0

## Troubleshooting

- **"ffmpeg not found"**: Install with `brew install ffmpeg`
- **Out of memory**: Reduce `--duration` or use a smaller model
- **Slow generation**: First run loads model (~9.5GB); subsequent runs are faster
