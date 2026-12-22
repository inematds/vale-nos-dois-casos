#!/usr/bin/env python3
"""dois_casos.py — separa o que vale fazer mesmo se a previsão não acontecer.

Uso: python3 dois_casos.py acoes.json [--json]
Cada ação: nome, se_acontece (0-3), se_nao_acontece (0-3), custo (0-3), da_para_desfazer (true/false).
As notas são suas: o programa só aplica a mesma regra a todas. Não usa internet nem IA.
"""
import argparse, json, sys
from pathlib import Path

GRUPOS = {
    "faca-agora": "Faça agora: ajuda nos dois casos e custa pouco",
    "planeje": "Planeje: ajuda nos dois casos, mas custa mais",
    "espere-o-sinal": "Espere o sinal: só ajuda se acontecer, e dá para fazer depois",
    "nao-faca": "Não faça por medo: só ajuda se acontecer, custa caro ou não tem volta",
    "tire-da-lista": "Tire da lista: não ajuda nem se a previsão acontecer",
}


def validar(a, i):
    if not isinstance(a, dict) or not str(a.get("nome", "")).strip():
        raise ValueError(f"ação {i}: falta o nome")
    for c in ("se_acontece", "se_nao_acontece", "custo"):
        v = a.get(c)
        if type(v) is not int or not 0 <= v <= 3:
            raise ValueError(f"ação {i} ({a['nome']}): {c} tem de ser 0, 1, 2 ou 3")
    if type(a.get("da_para_desfazer")) is not bool:
        raise ValueError(f"ação {i} ({a['nome']}): da_para_desfazer tem de ser true ou false")


def grupo(a):
    if a["se_acontece"] == 0:  # não serve de preparo; se for bom por outro motivo, decida à parte
        return "tire-da-lista"
    if a["se_nao_acontece"] > 0:
        return "faca-agora" if a["custo"] <= 1 else "planeje"
    return "espere-o-sinal" if a["da_para_desfazer"] and a["custo"] <= 2 else "nao-faca"


def separar(acoes):
    if not isinstance(acoes, list) or not acoes:
        raise ValueError("o arquivo precisa ter uma lista com pelo menos uma ação")
    for i, a in enumerate(acoes, 1):
        validar(a, i)
    r = {g: [] for g in GRUPOS}
    for a in sorted(acoes, key=lambda a: (-(a["se_acontece"] + a["se_nao_acontece"] - a["custo"]), a["nome"])):
        r[grupo(a)].append(a["nome"])
    return r


def main(argv=None):
    ap = argparse.ArgumentParser(description="Separa o que vale fazer mesmo se a previsão não acontecer.")
    ap.add_argument("arquivo"); ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    try:
        r = separar(json.loads(Path(a.arquivo).read_text(encoding="utf-8")))
    except (OSError, ValueError) as e:
        print(f"Não deu para ler: {e}", file=sys.stderr); return 2
    if a.json:
        print(json.dumps(r, ensure_ascii=False, indent=1))
    else:
        for g, t in GRUPOS.items():
            if r[g]:
                print(f"{t}\n" + "\n".join(f"  - {n}" for n in r[g]) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
