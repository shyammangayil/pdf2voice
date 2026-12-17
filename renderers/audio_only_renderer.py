import os
import subprocess
import tempfile
from core.models import AudioSegment


class AudioOnlyRenderer:

    def render(self, audio_segments: list[AudioSegment], output_path: str):
        if not audio_segments:
            raise ValueError("No audio segments to render")

        output_path = os.path.abspath(output_path)
        os.makedirs(os.path.dirname(output_path), exist_ok=True)

        with tempfile.TemporaryDirectory() as temp_dir:
            concat_file = os.path.join(temp_dir, "audio_list.txt")

            # Preserve the original chunk order.
            with open(concat_file, "w", encoding="utf-8") as f:
                for segment in audio_segments:
                    path = os.path.abspath(segment.file_path)
                    path = path.replace("\\", "/")
                    f.write(f"file '{path}'\n")

            cmd = [
                "ffmpeg", "-y",
                "-f", "concat",
                "-safe", "0",
                "-i", concat_file,
                "-vn",
                "-c:a", "aac",
                "-b:a", "192k",
                "-movflags", "+faststart",
                output_path
            ]

            result = subprocess.run(
                cmd, capture_output=True, text=True
            )

            if result.returncode != 0:
                raise RuntimeError(
                    f"Audio rendering failed:\n{result.stderr}"
                )

        print(f"Audio-only MP4 created: {output_path}")