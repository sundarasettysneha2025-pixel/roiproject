"""Tests for parsing the pipeline's reported frame count."""

from ablation import _parse_frame_count


def test_frame_count_uses_reported_value():
    assert _parse_frame_count("Video ended or frame could not be read.\nFRAMES_PROCESSED=42\n") == 42


def test_frame_count_does_not_assume_a_video_length():
    assert _parse_frame_count("Video ended or frame could not be read.") == 0


def test_frame_count_uses_last_report():
    assert _parse_frame_count("FRAMES_PROCESSED=2\nFRAMES_PROCESSED=19\n") == 19
