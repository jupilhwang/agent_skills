#!/usr/bin/env python3
"""Generate music using ACE-Step1.5-MLX model."""

import argparse
import sys
import time
from pathlib import Path

import numpy as np
from mlx_audio.tts.models.ace_step import Model
from mlx_audio.audio_io import write


MODEL_PATH = "/Users/jhwang/.omlx/models/mlx-community/ACE-Step1.5-MLX"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate music using ACE-Step1.5-MLX"
    )
    parser.add_argument(
        "--prompt",
        required=True,
        help="Text description of music to generate",
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Output MP3 file path (default: /tmp/ace-step-output_TIMESTAMP.mp3)",
    )
    parser.add_argument(
        "--duration",
        type=float,
        default=30.0,
        help="Duration in seconds (default: 30)",
    )
    parser.add_argument(
        "--no-normalize",
        action="store_true",
        default=False,
        help="Disable peak normalization (default: normalize enabled)",
    )
    return parser.parse_args()


def resolve_output_path(output: str | None) -> Path:
    if output:
        return Path(output)
    timestamp = int(time.time())
    return Path(f"/tmp/ace-step-output_{timestamp}.mp3")


def generate_audio(prompt: str, duration: float) -> tuple[np.ndarray, int]:
    """Load model and generate audio. Returns (audio_array, sample_rate)."""
    print(f"Loading model from {MODEL_PATH}...", file=sys.stderr)
    model = Model.from_pretrained(MODEL_PATH)

    print(f"Generating {duration}s of music...", file=sys.stderr)
    print(f"Prompt: {prompt}", file=sys.stderr)

    audio_chunks = []
    sample_rate = None

    for result in model.generate(
        text=prompt,
        duration=duration,
    ):
        audio = result.audio
        sr = result.sample_rate

        if hasattr(audio, "numpy"):
            chunk = np.array(audio)
        else:
            chunk = np.asarray(audio)

        audio_chunks.append(chunk)
        sample_rate = sr

    if not audio_chunks:
        raise RuntimeError("No audio was generated")

    audio_np = np.concatenate(audio_chunks, axis=0)
    return audio_np, sample_rate


def normalize_audio(audio: np.ndarray) -> tuple[np.ndarray, float, float]:
    """Normalize audio to peak 0.95 to avoid clipping.
    
    Args:
        audio: Input audio array
        
    Returns:
        Tuple of (normalized_audio, original_peak, gain_factor)
    """
    original_peak = np.max(np.abs(audio))
    if original_peak > 0:
        target_peak = 0.95
        gain = target_peak / original_peak
        normalized = audio * gain
        return normalized, original_peak, gain
    return audio.copy(), 0.0, 1.0


def save_mp3(audio: np.ndarray, sample_rate: int, output_path: Path, normalize: bool = True) -> Path:
    """Save audio array as MP3 using mlx_audio.audio_io.write.
    
    Args:
        audio: Audio data array
        sample_rate: Sample rate in Hz
        output_path: Output file path
        normalize: Whether to apply peak normalization (default: True)
        
    Returns:
        Path to the saved file
    """
    # Ensure 2D shape for stereo: (samples, channels)
    if audio.ndim == 1:
        audio = audio.reshape(-1, 1)
    
    # Apply normalization if enabled
    if normalize:
        audio, original_peak, gain = normalize_audio(audio)
        print(
            f"Normalized audio: peak {original_peak:.6f} → 0.95 (gain: {gain:.1f}x)",
            file=sys.stderr,
        )
    
    output_path.parent.mkdir(parents=True, exist_ok=True)
    write(str(output_path), audio, sample_rate, format="mp3")
    
    # Print summary
    file_size = output_path.stat().st_size
    duration = len(audio) / sample_rate
    peak = np.max(np.abs(audio))
    print(
        f"Saved: {duration:.2f}s audio, {file_size:,} bytes, peak amplitude: {peak:.4f}",
        file=sys.stderr,
    )
    
    return output_path


def main() -> int:
    args = parse_args()
    output_path = resolve_output_path(args.output)

    try:
        audio, sample_rate = generate_audio(args.prompt, args.duration)
        save_mp3(audio, sample_rate, output_path, normalize=not args.no_normalize)
        print(str(output_path))
        return 0
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
