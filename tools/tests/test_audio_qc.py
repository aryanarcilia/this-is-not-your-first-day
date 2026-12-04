import math, struct, sys, tempfile, unittest, wave
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "voice"))
import voice_tool as vt  # noqa: E402


def make_wav(path, seconds, amp, rate=24000):
    w = wave.open(str(path), "wb")
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate)
    frames = b"".join(struct.pack("<h", int(amp * 32767 * math.sin(2 * math.pi * 220 * i / rate)))
                      for i in range(int(seconds * rate)))
    w.writeframes(frames); w.close()


class AudioQcTest(unittest.TestCase):
    def test_flags(self):
        with tempfile.TemporaryDirectory() as d:
            silent, ok, short = Path(d, "s.wav"), Path(d, "o.wav"), Path(d, "x.wav")
            make_wav(silent, 0.64, 0.0005)          # "Reptiles." came back like this
            make_wav(ok, 3.0, 0.3)
            make_wav(short, 0.8, 0.3)
            self.assertIn("silent", vt.audio_qc(silent, "Reptiles.")["flags"])
            self.assertIn("very_short", vt.audio_qc(silent, "Reptiles.")["flags"])
            q = vt.audio_qc(ok, "Section A, the Central Computing Node and more words.")
            self.assertFalse(set(q["flags"]) & vt.BAD_QC)
            self.assertIn("short", vt.audio_qc(short, " ".join(["word"] * 20))["flags"])
            self.assertIn("number", vt.audio_qc(ok, "SCP sixty-eight twenty. Termination Attempt.")["flags"])
            self.assertNotIn("number", vt.audio_qc(ok, "One class of animal, the second file.")["flags"])


if __name__ == "__main__":
    unittest.main()
