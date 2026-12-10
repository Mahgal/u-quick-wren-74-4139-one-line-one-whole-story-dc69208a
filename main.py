"""One Line, One Whole Story. Writes the entry line to /output/entry.txt."""
import os
LINE = "She kept his voicemail for eleven years and played it every birthday, until her daughter answered it in his voice and said, 'Tell your mother I finally came home.'"
def main() -> None:
    line = LINE.strip()  # single gated line
    assert 1 <= len(line) <= 240, len(line)
    assert "\n" not in line
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
if __name__ == "__main__":
    main()
