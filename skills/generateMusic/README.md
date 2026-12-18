# generateMusic Skill

Generate music from text prompts using the ACE-Step1.5-MLX model on Apple Silicon.

## Overview

This skill wraps the ACE-Step1.5-MLX model (3.5B parameter flow-matching music generation) into an OpenCode skill that can be invoked from the agent. It produces MP3 files from natural language descriptions.

## Setup

```bash
cd /Users/jhwang/.config/opencode/skills/generateMusic
uv sync
```

## Usage

```bash
uv run python generate_music.py --prompt "upbeat electronic pop" --output /tmp/song.mp3 --duration 30
```

## How It Works

1. Loads the ACE-Step1.5-MLX model from the local model directory
2. Generates audio based on the text prompt using flow-matching diffusion
3. Converts the raw audio to MP3 format using ffmpeg (via mlx-audio's audio_io)
4. Saves the MP3 file and prints the path to stdout

## Requirements

- Python 3.14+
- Apple Silicon Mac
- ffmpeg (`brew install ffmpeg`)
- Model files at `/Users/jhwang/.omlx/models/mlx-community/ACE-Step1.5-MLX`
