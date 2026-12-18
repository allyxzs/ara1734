import json, sys
from .core import analyze, demo_input, grafico_svg, print_report
from .server import serve

def _lang(args):
    if "--lang" in args:
        i = args.index("--lang")
        if i + 1 < len(args) and args[i+1] in ("en", "pt", "es"):
            return args[i+1]
    return "en"

def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    lang = _lang(args)
    if not args:
        print("usage: ara1734 <demo [--lang en|pt|es]|call <file.json>|grafico [out.svg]|serve|--version>", file=sys.stderr)
        return 1
    cmd = args[0]
    if cmd in ("--version", "version"):
        print("ara1734 1.0.0"); return 0
    if cmd == "demo":
        print_report(analyze(demo_input()), lang); return 0
    if cmd == "call":
        if len(args) < 2:
            print("usage: ara1734 call <file.json>", file=sys.stderr); return 1
        with open(args[1], encoding="utf-8") as f:
            inp = {**demo_input(), **json.load(f)}
        print_report(analyze(inp), lang); return 0
    if cmd == "grafico":
        svg = grafico_svg()
        if len(args) >= 2:
            with open(args[1], "w", encoding="utf-8") as f: f.write(svg)
            print("wrote", args[1])
        else:
            sys.stdout.write(svg)
        return 0
    if cmd == "serve":
        serve(); return 0
    print("usage: ara1734 <demo [--lang en|pt|es]|call <file.json>|grafico [out.svg]|serve|--version>", file=sys.stderr)
    return 1
