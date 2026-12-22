# Playbook: Vale nos Dois Casos

From an empty folder to a working kit.

## What you’ll build

A program that uses the same criteria for every preparedness idea and sorts out what’s worth doing and what’s driven by fear.

```
prediction → verified source → scored ideas → one rule for all → groups in order
```

## Before you start

- Python 3.8 or later. Tested on Linux on December 22, 2026.
- Cost: none. If you use Claude Code or Codex, your existing subscription covers it.

## Final file layout

| File | What it’s for |
|---|---|
| `README.en.md` | overview and commands |
| `PLAYBOOK.en.md` | this manual |
| `dois_casos.py` | the program |
| `exemplos/acoes.json` | 11 ideas we scored |
| `FONTES.en.md` | the 4 claims we checked, with links and dates |
| `tests/test_dois_casos.py` | 7 tests |

## Step 1: Create the folder

Who does it: 🧠 you

```bash
mkdir -p vale-nos-dois-casos/tests vale-nos-dois-casos/exemplos
cd vale-nos-dois-casos
git init
```

Check with `ls` → you should see the folders you created.

## Step 2: Create the example file

Who does it: 🧠 you

Put this in `exemplos/acoes.json`:

```json
[
 {"nome": "Trocar as senhas repetidas e ligar a verificação em duas etapas", "se_acontece": 3, "se_nao_acontece": 3, "custo": 1, "da_para_desfazer": true},
 {"nome": "Combinar com a família uma palavra de segurança e um ponto de encontro", "se_acontece": 3, "se_nao_acontece": 1, "custo": 0, "da_para_desfazer": true},
 {"nome": "Imprimir os contatos e documentos importantes", "se_acontece": 2, "se_nao_acontece": 1, "custo": 0, "da_para_desfazer": true},
 {"nome": "Ter mais de um jeito de pagar", "se_acontece": 3, "se_nao_acontece": 2, "custo": 1, "da_para_desfazer": true},
 {"nome": "Guardar uma quantia pequena em dinheiro trocado", "se_acontece": 2, "se_nao_acontece": 1, "custo": 1, "da_para_desfazer": true},
 {"nome": "Guardar água e comida para 72 horas", "se_acontece": 3, "se_nao_acontece": 1, "custo": 1, "da_para_desfazer": true},
 {"nome": "Montar uma reserva de emergência", "se_acontece": 3, "se_nao_acontece": 3, "custo": 3, "da_para_desfazer": true},
 {"nome": "Comprar um gerador", "se_acontece": 2, "se_nao_acontece": 0, "custo": 3, "da_para_desfazer": true},
 {"nome": "Deixar uma mala pronta na porta", "se_acontece": 1, "se_nao_acontece": 0, "custo": 1, "da_para_desfazer": true},
 {"nome": "Sacar todo o dinheiro do banco", "se_acontece": 1, "se_nao_acontece": 0, "custo": 3, "da_para_desfazer": false},
 {"nome": "Repassar todo alerta que chega no grupo", "se_acontece": 0, "se_nao_acontece": 0, "custo": 1, "da_para_desfazer": false}
]
```

Check with `ls exemplos` → you should see acoes.json.

## Step 3: Create the program

Who does it: 🤖 Claude Code or Codex

Paste this prompt:

```
Create dois_casos.py in plain Python. It reads a JSON file with a list of actions. Each action has the fields nome, se_acontece, se_nao_acontece, custo, and da_para_desfazer. The se_acontece, se_nao_acontece, and custo fields are integers from 0 to 3, and da_para_desfazer is true or false. Reject any score outside the range and show a clear message. Apply these rules in order. If se_acontece is 0, put it in “Tire da lista” (Take it off the list). If both benefit scores are greater than 0 and the cost is 1 or less, put it in “Faça agora” (Do it now). If both benefit scores are greater than 0 and the cost is higher, put it in “Planeje” (Plan it). If the action only helps if the event happens, can be undone, and costs 2 or less, put it in “Espere o sinal” (Wait for the signal). Put everything else in “Não faça por medo” (Don’t do it out of fear). Sort by the sum of the benefit scores minus the cost.
```

You can find the finished version in [`dois_casos.py`](dois_casos.py). Compare it with yours.

Check with `python3 dois_casos.py --help` → you should see the program’s help text.

## Step 4: Create the tests

Who does it: 🤖 Claude Code or Codex

Copy [`tests/test_dois_casos.py`](tests/test_dois_casos.py) from the repository to the `tests` folder. There are 7 tests. If your program uses different function names, ask the AI to update the program and keep the tests as they are.

Check with `python3 -m unittest discover -s tests` → the output should end with `OK`.

## Step 5: Run the program

Who does it: ⚙️ the program

Check with `python3 dois_casos.py exemplos/acoes.json` → “Sacar todo o dinheiro do banco” (Withdraw all your money from the bank) should appear under “Não faça por medo” (Don’t do it out of fear).

## Scheduling

Run the program whenever you need to make a decision. There’s no schedule to set up.

## Troubleshooting

- **`tem de ser 0, 1, 2 ou 3` (must be 0, 1, 2, or 3):** The score is in quotes or outside the range. Enter just the number.
- **`da_para_desfazer tem de ser true ou false` (da_para_desfazer must be true or false):** In JSON, write `true` in English without quotes.

## Next steps

- Try a different forecast about your job, the weather, or how your company is doing.
- Change the criteria in the `grupo` function and update the tests to match.
