"""Wrap assets/contribution-snake.svg in a matching dark terminal card."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SNAKE_SVG = ROOT / "assets" / "contribution-snake.svg"
MARKER = "<title>Contribution Snake — Ravindu Saranga</title>"


def main() -> None:
    raw = SNAKE_SVG.read_text()
    if MARKER in raw:
        return
    wrapped = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="260" viewBox="0 0 1000 260" role="img">\n'
        f"  {MARKER}\n"
        '  <rect x="1" y="1" width="998" height="258" rx="14" fill="#0d1518" stroke="#304532" stroke-width="1.5"/>\n'
        '  <path d="M1 15 Q1 1 15 1 H985 Q999 1 999 15 V40 H1 Z" fill="#091012"/>\n'
        '  <line x1="1" y1="40" x2="999" y2="40" stroke="#223325" stroke-width="1"/>\n'
        '  <circle cx="24" cy="21" r="5" fill="#b0e56b"/>\n'
        '  <circle cx="42" cy="21" r="5" fill="#38d9dc"/>\n'
        '  <circle cx="60" cy="21" r="5" fill="#71c9fa"/>\n'
        '  <text x="82" y="25" font-family="monospace" font-size="11.5" font-weight="bold" fill="#b0e56b" letter-spacing="2">CONTRIBUTION SNAKE</text>\n'
        '  <text x="976" y="25" text-anchor="end" font-family="monospace" font-size="11" fill="#8baca5">LAST 52 WEEKS</text>\n'
        '  <svg x="60" y="42" width="880" height="192">\n'
        f"    {raw}\n"
        "  </svg>\n"
        '  <text x="28" y="242" font-family="monospace" font-size="10.5" fill="#8baca5">SNAKE</text>\n'
        '  <rect x="70" y="233" width="22" height="10" rx="5" fill="#38d9dc"/>\n'
        '  <text x="838" y="242" text-anchor="end" font-family="monospace" font-size="10.5" fill="#8baca5">LESS</text>\n'
        '  <rect x="848" y="233" width="11" height="11" rx="2" fill="#131f22" stroke="#223325"/>\n'
        '  <rect x="864" y="233" width="11" height="11" rx="2" fill="#2d482b"/>\n'
        '  <rect x="880" y="233" width="11" height="11" rx="2" fill="#577538"/>\n'
        '  <rect x="896" y="233" width="11" height="11" rx="2" fill="#8bb94f"/>\n'
        '  <rect x="912" y="233" width="11" height="11" rx="2" fill="#b0e56b"/>\n'
        '  <text x="932" y="242" font-family="monospace" font-size="10.5" fill="#8baca5">MORE</text>\n'
        "</svg>\n"
    )
    SNAKE_SVG.write_text(wrapped)


if __name__ == "__main__":
    main()
