from pathlib import Path
import subprocess

def main():

    import anki_audio

    audio_pkg_path = Path(anki_audio.__file__).parent

    processes = []
    for cmd_name in ["mpv", "lame"]:
        cmd_path = audio_pkg_path / cmd_name
        proc = subprocess.Popen(
            [str(cmd_path), "--version"],
        )
        processes.append(proc)
    for proc in processes:
        proc.wait()
