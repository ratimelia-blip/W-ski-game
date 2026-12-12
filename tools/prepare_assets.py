"""Copy the web game into the Android app's assets.

Usage: python3 tools/prepare_assets.py path/to/game/index.html

Changes made for the app version:
- the leaderboard box is hidden (it only works inside Claude)
- the Nunito font loads from the bundled files in assets/fonts, so it works offline
"""
import re, sys, pathlib

src = pathlib.Path(sys.argv[1]).read_text()
a = src.index("function lbBox(){"); b = src.index("\n", a)
src = src[:a] + "function lbBox(){return ''} // the leaderboard works only inside Claude" + src[b:]
src = re.sub(r'<link rel="preconnect" href="https://fonts.googleapis.com">\n?', '', src)
src = re.sub(r'<link href="https://fonts.googleapis.com/css2[^"]*" rel="stylesheet">\n?', '', src)
faces = "".join(
    f"@font-face{{font-family:Nunito;font-weight:{w};font-style:normal;font-display:swap;src:url(fonts/nunito-latin-{w}-normal.woff2) format('woff2')}}\n"
    for w in (600, 700, 800))
src = src.replace("<style>", "<style>\n" + faces, 1)
out = pathlib.Path(__file__).resolve().parent.parent / "app/src/main/assets/index.html"
out.write_text(src)
print("wrote", out)
