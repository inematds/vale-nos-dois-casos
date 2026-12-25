# Vale nos Dois Casos

[![Vale nos Dois Casos](guia/assets/banner-en.jpg)](https://inematds.github.io/vale-nos-dois-casos/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Vale nos Dois Casos is a free kit for anyone who heard a scary prediction about 2027 and is unsure what to do. You list your ideas, score them from 0 to 3, and say whether you can undo each one. The program sorts them into five groups based on what to do now, what to plan, what can wait for a signal, what comes from fear alone, and what to take off the list. The kit also includes four claims checked against their original sources. It makes no predictions or investment recommendations.

## 📖 User guide

Full guide (landing page and step-by-step instructions) — **https://inematds.github.io/vale-nos-dois-casos/guia/en/**

Build it from scratch — [PLAYBOOK.en.md](PLAYBOOK.en.md)

## Get started by pasting this prompt into your AI assistant

Open Claude Code or Codex and paste this prompt.

```
Read the repository at https://github.com/inematds/vale-nos-dois-casos (README.en.md, FONTES.en.md, and dois_casos.py). Explain in plain language how it sorts ideas. Do not install or change anything until I say yes. Then ask me which prediction worries me and help me tell facts, accounts, and opinions apart. Always give the source and date. If you cannot find a source, say so. Then ask me what I am thinking about doing. For each idea, ask me to score three things from 0 to 3: how much it helps if the prediction comes true, how much it helps if it does not, and how much it costs. Also ask whether I can undo it. Do not score anything for me. Run the program and show me the groups. Do not recommend investments or scare me.
```

**Don’t have Claude Code or Codex?** They may require a subscription. The [guide](https://inematds.github.io/vale-nos-dois-casos/guia/en/) has a worksheet you can use right on the page to test your ideas for free, with no installation.
**Where can you download it?** There is no installer. The repository is at https://github.com/inematds/vale-nos-dois-casos.

## How much it costs

The guide, the kit, and the worksheet on the guide page are free. The program runs on your computer, with no account and no usage fees. You pay only if you want help from Claude Code or Codex, which may require a paid subscription: check the price on the official website.

- **🧠 AI:** Optional. It reads the kit, explains it, helps you check the prediction, asks for your scores, and runs the program. The conversation counts toward your plan’s usage limit.
- **⚙️ Software, no AI:** The Python program and the worksheet on the guide page sort your ideas into groups. They don’t call any AI and don’t cost anything.

## What’s in the kit

This kit helps you stay calm and decide what to do when you hear a scary prediction, starting with the steps that are worth taking even if nothing happens. Here’s what you get:

**The main pieces**

- **[Program that sorts your ideas](dois_casos.py)**: reads your scores, applies the same rule to every idea, and shows the list in up to five groups, in order.
- **[Sample list with 11 ideas](exemplos/acoes.json)**: comes with ideas that are already scored, from the reused password to the generator, so you can copy them and replace them with yours.
- **[Four news stories that have been checked](FONTES.en.md)**: shows what's going around, what the source says, and a label: confirmed or half true. It includes the links.

**What else is included**

- **[Playbook for building it from scratch](PLAYBOOK.en.md)**: teaches you to build the kit in five steps, with a ready-made prompt for the AI and a check at each step.
- **[Seven automated tests](tests/test_dois_casos.py)**: checks that the program sorts the groups correctly, keeps the order, and rejects a wrong score or an empty list.

---

## Technical setup

You need **Python 3.8 or later**. The program uses only the standard library and runs locally without internet access or AI.

```bash
git clone https://github.com/inematds/vale-nos-dois-casos.git
cd vale-nos-dois-casos
python3 -m unittest discover -s tests
```

All 7 tests must pass, and the output must end with `OK`.

### Commands

The program replies in Portuguese; ask your AI to translate the output.

| Command | What it does |
|---|---|
| `python3 dois_casos.py exemplos/acoes.json` | Shows the groups for the example |
| `cp exemplos/acoes.json minhas-acoes.json` | Creates your list so you can change the names and scores |
| `python3 dois_casos.py minhas-acoes.json` | Sorts your ideas into groups |

Exit code 0 means the groups are ready. Exit code 2 means there is an error in the file, and the program explains it.

### Files

| File | What it contains |
|---|---|
| `dois_casos.py` | The program |
| `exemplos/acoes.json` | 11 ideas with our scores |
| `FONTES.en.md` | The 4 claims we checked, with links and dates |
| `tests/test_dois_casos.py` | 7 tests |

### How it decides

- If `se_acontece` is 0, take the idea off the list. It does nothing to help you prepare. If it has another benefit, consider it separately.
- If both benefit scores are above 0 and `custo` is 1 or less, do it now. If the cost is 2 or 3, plan it.
- If it only helps when the prediction comes true, wait for the signal if you can undo it and the cost is 2 or less. Otherwise, avoid acting out of fear.
- Within each group, the program ranks ideas by adding the two benefit scores and subtracting the cost.

## The process from start to finish

1. 🧠 Write the prediction in one sentence and check who said it.
2. 🧠 List your ideas and score them. `cp exemplos/acoes.json minhas-acoes.json`
3. ⚙️ Sort the ideas into groups. `python3 dois_casos.py minhas-acoes.json`
4. 🧠 Do one thing from the first group today. Write the signal next to each idea that can wait.

🧠 you · ⚙️ program

## License

MIT. Free and open content from [INEMA.CLUB](https://inema.club).
