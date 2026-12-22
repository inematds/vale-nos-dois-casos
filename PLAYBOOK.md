# Playbook: Vale nos Dois Casos

Da pasta vazia ao kit funcionando.

## O que você vai construir

Um programa que aplica a mesma régua a toda ideia de preparação e separa o que vale fazer do que é só medo.

```
previsão → fonte conferida → ideias com notas → régua única → grupos em ordem
```

## Antes de começar

- Python 3.8 ou mais novo. Testado em Linux em 22/12/2026.
- Custo: nenhum. Se usar o Claude Code ou o Codex, conta a assinatura que você já tem.

## A árvore final

| Arquivo | Para que serve |
|---|---|
| `README.md` | apresentação e comandos |
| `PLAYBOOK.md` | este manual |
| `dois_casos.py` | o programa |
| `exemplos/acoes.json` | 11 ideias com notas nossas |
| `FONTES.md` | as 4 afirmações conferidas, com link e data |
| `tests/test_dois_casos.py` | 7 testes |

## Passo 1: Criar a pasta

Quem faz: 🧠 você

```bash
mkdir -p vale-nos-dois-casos/tests vale-nos-dois-casos/exemplos
cd vale-nos-dois-casos
git init
```

Conferência: `ls` → aparecem as pastas criadas.

## Passo 2: Criar o arquivo de exemplo

Quem faz: 🧠 você

Conteúdo de `exemplos/acoes.json`:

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

Conferência: `ls exemplos` → aparece acoes.json.

## Passo 3: Criar o programa

Quem faz: 🤖 Claude Code ou Codex

Cole este pedido:

```
Crie dois_casos.py, em Python puro. Ele lê um JSON com uma lista de ações: nome, se_acontece, se_nao_acontece e custo (inteiros de 0 a 3) e da_para_desfazer (true ou false). Recuse nota fora da faixa, com mensagem clara. Grupos, nesta ordem: se_acontece igual a 0 = tire da lista; as duas ajudas maiores que 0 e custo até 1 = faça agora; as duas maiores que 0 e custo maior = planeje; se só ajuda se acontecer, dá para desfazer e custa até 2 = espere o sinal; o resto = não faça por medo. Ordene pela soma das ajudas menos o custo.
```

A versão pronta está em [`dois_casos.py`](dois_casos.py). Compare com a sua.

Conferência: `python3 dois_casos.py --help` → mostra a ajuda do programa.

## Passo 4: Criar os testes

Quem faz: 🤖 Claude Code ou Codex

Copie [`tests/test_dois_casos.py`](tests/test_dois_casos.py) do repositório para a pasta `tests`. São 7 testes. Se o seu programa usa outros nomes de função, peça à IA para ajustar o programa, não os testes.

Conferência: `python3 -m unittest discover -s tests` → termina em `OK`.

## Passo 5: Rodar de verdade

Quem faz: ⚙️ programa

Conferência: `python3 dois_casos.py exemplos/acoes.json` → “Sacar todo o dinheiro do banco” aparece em “Não faça por medo”.

## Agendamento

Não precisa. É um programa que você roda quando quer decidir.

## Quando der errado

- **`tem de ser 0, 1, 2 ou 3`:** A nota está entre aspas ou fora da faixa. Escreva só o número.
- **`da_para_desfazer tem de ser true ou false`:** No JSON é `true`, em inglês e sem aspas.

## Próximos passos

- Troque a previsão: emprego, clima ou a saúde da empresa.
- Mude a régua na função `grupo` e ajuste os testes junto.
