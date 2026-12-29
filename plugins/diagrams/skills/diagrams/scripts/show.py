#!/usr/bin/env python3
"""Show a diagram (.mmd, .svg or .png) as an image in a Rex pane.

Usage: show.py FILE

Agent harnesses capture their tools' output, so image escape codes printed by a
tool never reach the terminal. This opens a pane beside the agent, and the pane
draws the image itself with the Kitty graphics protocol.
"""
import base64
import fcntl
import os
import select
import signal
import struct
import subprocess
import sys
import termios
import tty

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def to_png(path):
    base, ext = os.path.splitext(path)
    png = base + ".png"
    if ext == ".png":
        return path
    if ext == ".svg":
        cmd, env = ["sips", "-s", "format", "png", path, "--out", png], None
    elif ext in (".mmd", ".mermaid"):
        cmd = ["npx", "-y", "@mermaid-js/mermaid-cli",
               "-i", path, "-o", png, "-s", "2", "-b", "white"]
        env = dict(os.environ)
        if os.path.exists(CHROME):
            env.setdefault("PUPPETEER_SKIP_DOWNLOAD", "1")
            env.setdefault("PUPPETEER_EXECUTABLE_PATH", CHROME)
    else:
        sys.exit(f"Unsupported file type: {ext}")
    if os.path.exists(png):
        os.remove(png)
    done = subprocess.run(cmd, env=env, capture_output=True, text=True)
    if done.returncode or not os.path.exists(png):
        sys.exit(f"Could not render {path}:\n{done.stdout}{done.stderr}")
    return png


def draw(data):
    width, height = struct.unpack(">II", data[16:24])
    rows, cols, xpix, ypix = struct.unpack(
        "HHHH", fcntl.ioctl(1, termios.TIOCGWINSZ, b"\0" * 8))
    cell = (ypix / rows) / (xpix / cols) if xpix and ypix else 2
    # Largest size that fits the pane, one row being kept for the hint.
    fit = min(cols, int((rows - 1) * cell * width / height))
    encoded = base64.b64encode(data)
    chunks = [encoded[i:i + 4096] for i in range(0, len(encoded), 4096)]
    out = b"\x1b_Ga=d,d=A,q=2\x1b\\\x1b[2J\x1b[H"
    for i, chunk in enumerate(chunks):
        head = b"a=T,f=100,q=2,C=1,c=%d," % max(fit, 1) if i == 0 else b""
        out += b"\x1b_G%sm=%d;%s\x1b\\" % (head, i < len(chunks) - 1, chunk)
    out += b"\x1b[%d;1Hq to close" % rows
    sys.stdout.buffer.write(out)
    sys.stdout.buffer.flush()


def view(png):
    with open(png, "rb") as f:
        data = f.read()
    # A resize writes to the pipe, which wakes select() to draw again.
    wake_r, wake_w = os.pipe()
    os.set_blocking(wake_w, False)
    signal.set_wakeup_fd(wake_w)
    signal.signal(signal.SIGWINCH, lambda *_: None)
    old = termios.tcgetattr(0)
    tty.setcbreak(0)
    try:
        draw(data)
        while True:
            ready = select.select([0, wake_r], [], [])[0]
            if wake_r in ready:
                os.read(wake_r, 1024)
                draw(data)
            if 0 in ready and os.read(0, 1) in (b"q", b""):
                return
    except KeyboardInterrupt:
        pass
    finally:
        termios.tcsetattr(0, termios.TCSANOW, old)


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--view":
        return view(sys.argv[2])
    if len(sys.argv) != 2:
        sys.exit("Usage: show.py FILE")
    block = os.environ.get("REX_BLOCK")
    if not block:
        sys.exit("Not in a Rex terminal: use a fenced mermaid block instead.")
    png = to_png(os.path.abspath(sys.argv[1]))
    done = subprocess.run(
        ["rex", "split", "-b", block, "--split=right", "--focus=false",
         "--label", "Diagram", "--", sys.executable, os.path.abspath(__file__),
         "--view", png])
    sys.exit(done.returncode)


if __name__ == "__main__":
    main()
