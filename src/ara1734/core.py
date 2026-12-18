"""American Football Play Caller core: deterministic heuristics, standard library only."""
import json

def clamp(v, lo, hi): return max(lo, min(hi, v))
def absf(v): return abs(v)
def maxf(a, b): return max(a, b)
def minf(a, b): return min(a, b)

FIELD_DEFS = {"down": [1, 4, 2], "distance": [1, 30, 6], "yard_line": [1, 99, 68], "score_diff": [-21, 21, -3], "minutes_left": [0, 60, 8], "timeouts": [0, 3, 2]}
REC_TEXTS = {"en": {"rec_high": "Attack the sticks — conversion odds favour aggression", "rec_mid": "Balanced call — play-action keeps both doors open", "rec_low": "Protect field position — a punt can be a weapon", "rec_warn": "Fourth down: decide with the chart, not the crowd"}, "pt": {"rec_high": "Ataque a linha de conversão — as chances favorecem agressividade", "rec_mid": "Chamada equilibrada — o play-action mantém as duas portas abertas", "rec_low": "Proteja a posição de campo — um punt pode ser uma arma", "rec_warn": "Quarta descida: decida com a tabela, não com a torcida"}, "es": {"rec_high": "Ataca la línea de conversión — las probabilidades favorecen la agresividad", "rec_mid": "Llamada equilibrada — el play-action mantiene ambas puertas abiertas", "rec_low": "Protege la posición de campo — un despeje puede ser un arma", "rec_warn": "Cuarto down: decide con la tabla, no con la grada"}}
METRIC_LABELS = {"en": {"conversion": "Conversion chance", "field_position": "Field position", "urgency": "Clock urgency", "pass_lean": "Pass lean"}, "pt": {"conversion": "Chance de conversão", "field_position": "Posição de campo", "urgency": "Urgência do relógio", "pass_lean": "Tendência ao passe"}, "es": {"conversion": "Probabilidad de conversión", "field_position": "Posición de campo", "urgency": "Urgencia del reloj", "pass_lean": "Tendencia al pase"}}
TITLES = {"en": "American Football Play Caller", "pt": "Chamador de Jogadas de Futebol Americano", "es": "Llamador de Jugadas de Fútbol Americano"}
CHIPS = ["play_action", "quick_game", "deep_shot", "clock_stop", "punt_pin"]

def demo_input():
    return {k: float(v[2]) for k, v in FIELD_DEFS.items()}

def analyze(raw):
    inp = demo_input()
    for k, (lo, hi, df) in FIELD_DEFS.items():
        try:
            v = float(raw.get(k, df))
        except (TypeError, ValueError, AttributeError):
            v = float(df)
        inp[k] = clamp(v, lo, hi)
    down = inp['down']
    distance = inp['distance']
    yard_line = inp['yard_line']
    score_diff = inp['score_diff']
    minutes_left = inp['minutes_left']
    timeouts = inp['timeouts']
    conversion = clamp(88.0-distance*3.2-(down-1.0)*7.0+(yard_line-50.0)*0.08,3.0,97.0)
    field_position = clamp(yard_line,0.0,100.0)
    urgency = clamp((60.0-minutes_left)*0.9+maxf(0.0,0.0-score_diff)*2.2-timeouts*3.0,0.0,100.0)
    pass_lean = clamp(35.0+distance*2.4+(down-1.0)*6.0+urgency*0.15,0.0,100.0)
    score = clamp(conversion*0.55+(100.0-absf(pass_lean-55.0))*0.20+field_position*0.15+(100.0-urgency)*0.10,0.0,100.0)
    if down >= 4.0:
        rec = "rec_warn"
    elif score >= 72:
        rec = "rec_high"
    elif score >= 50:
        rec = "rec_mid"
    else:
        rec = "rec_low"
    metrics = [{"k": "conversion", "v": f"{conversion:.0f}%", "raw": conversion}, {"k": "field_position", "v": f"{field_position:.0f}", "raw": field_position}, {"k": "urgency", "v": f"{urgency:.0f}", "raw": urgency}, {"k": "pass_lean", "v": f"{pass_lean:.0f}%", "raw": pass_lean}]
    return {
        "metrics": metrics,
        "rows": [{"k": "score", "v": f"{score:.1f}"},
                 {"k": "recommendation", "v": "@" + rec}],
        "chips": list(CHIPS),
        "hero": {"values": [m["raw"] for m in metrics],
                  "labels": [m["k"] for m in metrics]},
        "score": score,
        "recommendation": rec,
    }

def print_report(r, lang="en"):
    if lang not in TITLES:
        lang = "en"
    print(TITLES[lang])
    for m in r["metrics"]:
        print(f"{METRIC_LABELS[lang][m['k']]}: {m['v']}")
    print(f"{'Score' if lang == 'en' else 'Índice'}: {r['score']:.1f}/100")
    rec_word = {"pt": "Recomendação", "es": "Recomendación"}.get(lang, "Recommendation")
    print(f"{rec_word}: {REC_TEXTS[lang][r['recommendation']]}")

def grafico_svg():
    r = analyze(demo_input())
    labels = ["Conversion chance", "Field position", "Clock urgency", "Pass lean"]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="760" height="360" viewBox="0 0 760 360">'
           f'<rect width="760" height="360" rx="24" fill="#100a24"/>'
           f'<text x="40" y="42" fill="#a78bfa" font-size="22" font-weight="800">ARA 1734 — American Football Play Caller (demo)</text>']
    for i, m in enumerate(r["metrics"]):
        scale = 10.0 if m["raw"] > 100 else 1.0
        w = clamp(m["raw"] / scale * 5.6, 4.0, 560.0)
        y = 70 + i * 62
        out.append(f'<text x="40" y="{y+18}" fill="#cbd5e1" font-size="16">{labels[i]}</text>'
                   f'<rect x="40" y="{y+26}" width="{w:.1f}" height="20" rx="10" fill="#a78bfa"/>'
                   f'<text x="{52+w:.1f}" y="{y+42}" fill="#f4f7f5" font-size="16" font-weight="700">{m["v"]}</text>')
    out.append(f'<text x="40" y="340" fill="#94a3b8" font-size="14">score {r["score"]:.1f}/100 · deterministic offline demo · 2026-12-18</text></svg>')
    return "".join(out) + "\n"
