# Playbook: Vale nos Dois Casos

From an empty folder to a working kit.

## What you’ll build

A program that uses the same criteria for every preparedness idea and helps you decide which actions are worth taking and which are driven by fear.

```
previsão → fonte conferida → ideias com notas → régua única → grupos em ordem
```

## Before you start

- Python 3.8 or later. Tested on Linux on December 22, 2026.
- No extra cost. If you use Claude Code or Codex, you can use your existing subscription.

## Final file layout

| File | What it’s for |
|---|---|
| `README.md` | Overview and commands |
| `PLAYBOOK.md` | This manual |
| `dois_casos.py` | The program |
| `exemplos/acoes.json` | 10 ideas with our scores |
| `FONTES.md` | The 4 claims we checked, with a link and date for each |
| `tests/test_dois_casos.py` | 6 tests |

## Step 1: Create the folder

Who does it? 🧠 You

```bash
mkdir -p vale-nos-dois-casos/tests vale-nos-dois-casos/exemplos
cd vale-nos-dois-casos
git init
```

Run `ls` and check that the folders you created appear.

## Step 2: Create the example file

Who does it? 🧠 You

Copy this into `exemplos/acoes.json`.

```json
[
 {"nome": "Trocar as senhas repetidas e ligar a verificação em duas etapas", "se_acontece": 3, "se_nao_acontece": 3, "custo": 1, "da_para_desfazer": true},
 {"nome": "Combinar com a família uma palavra de segurança e um ponto de encontro", "se_acontece": 3, "se_nao_acontece": 1, "custo": 0, "da_para_desfazer": true},
 {"nome": "Imprimir os contatos e documentos importantes", "se_acontece": 2, "se_nao_acontece": 1, "custo": 0, "da_para_desfazer": true},
 {"nome": "Ter mais de um jeito de pagar", "se_acontece": 3, "se_nao_acontece": 2, "custo": 1, "da_para_desfazer": true},
 {"nome": "Guardar água e comida para 72 horas", "se_acontece": 3, "se_nao_acontece": 1, "custo": 1, "da_para_desfazer": true},
 {"nome": "Montar uma reserva de emergência", "se_acontece": 3, "se_nao_acontece": 3, "custo": 3, "da_para_desfazer": true},
 {"nome": "Comprar um gerador", "se_acontece": 2, "se_nao_acontece": 0, "custo": 3, "da_para_desfazer": true},
 {"nome": "Deixar uma mala pronta na porta", "se_acontece": 1, "se_nao_acontece": 0, "custo": 1, "da_para_desfazer": true},
 {"nome": "Sacar todo o dinheiro do banco", "se_acontece": 1, "se_nao_acontece": 0, "custo": 3, "da_para_desfazer": false},
 {"nome": "Repassar todo alerta que chega no grupo", "se_acontece": 0, "se_nao_acontece": 0, "custo": 1, "da_para_desfazer": false}
]
```

Run `ls exemplos` and check that acoes.json appears.

## Step 3: Create the program

Who does it? 🤖 Claude Code or Codex

Paste this prompt.

```
Create dois_casos.py in pure Python. It reads a JSON file with a list of actions. Each action has nome, se_acontece, se_nao_acontece, custo, and da_para_desfazer. The two benefit scores and custo are integers from 0 to 3, and da_para_desfazer is true or false. Reject any score outside the range and show a clear error message. If se_nao_acontece > 0 and custo is at most 1, put the action in “Faça agora” (Do it now). If se_nao_acontece > 0 and the cost is higher, use “Planeje” (Plan for it). If both benefit scores are zero, use “Tire da lista” (Remove it from the list). If the action only helps when the event happens, can be undone, and costs at most 2, use “Espere o sinal” (Wait for the signal). Put everything else in “Não faça por medo” (Don’t do it out of fear). Sort by the sum of the two benefit scores minus the cost.
```

The finished version is in [`dois_casos.py`](dois_casos.py). Compare it with yours.

Run `python3 dois_casos.py --help` and check that it shows the program’s help.

## Step 4: Create the tests

Who does it? 🤖 Claude Code or Codex

Copy [`tests/test_dois_casos.py`](tests/test_dois_casos.py) from the repository into the `tests` folder. There are 6 tests. If your program uses different function names, ask the AI to make the program match the tests.

Run `python3 -m unittest discover -s tests` and check that it ends with `OK`.

## Step 5: Run the program

Who does it? ⚙️ The program

Run `python3 dois_casos.py exemplos/acoes.json` and check that “Sacar todo o dinheiro do banco” (Withdraw all your money from the bank) appears under “Não faça por medo” (Don’t do it out of fear).

## Scheduling

You can run the program whenever you want to make a decision.

## Troubleshooting

- **`tem de ser 0, 1, 2 ou 3`** (must be 0, 1, 2, or 3). The score is in quotes or outside the allowed range. Enter just the number.
- **`da_para_desfazer tem de ser true ou false`** (da_para_desfazer must be true or false). In JSON, write `true` in English and without quotes.

## Next steps

- Try a different prediction about your job, the weather, or how the company is doing.
- Change the criteria in the `grupo` function and update the tests to match.
