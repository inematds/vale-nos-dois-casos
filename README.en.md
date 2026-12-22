# Vale nos Dois Casos

[![Vale nos Dois Casos](guia/assets/banner-en.jpg)](https://inematds.github.io/vale-nos-dois-casos/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Vale nos Dois Casos is a free kit for anyone who has heard a scary prediction about 2027 and is unsure what to do. You list your ideas, score them from 0 to 3, and say whether you can undo each one. The program sorts your ideas into what to do now, what to plan, what can wait for a sign, and what comes from fear alone. The kit also includes four claims checked against their sources. It doesn't predict the future or recommend investments.

## 📖 User guide

Full guide (landing page + step-by-step instructions): **https://inematds.github.io/vale-nos-dois-casos/guia/en/**

Build it from scratch: [PLAYBOOK.en.md](PLAYBOOK.en.md)

## To get started, paste this prompt into your AI

Open Claude Code or Codex and paste:

```
Read the repository at https://github.com/inematds/vale-nos-dois-casos (the README, FONTES.md, and dois_casos.py). Explain in simple language how it sorts ideas. Ask for my permission before you install or change anything. Then ask me which prediction worries me and help me sort out what is fact, what is someone's account, and what is opinion. Always include the source and date. If you can't find a source, say so. Then ask me what I'm thinking about doing. For each idea, ask me to score three things from 0 to 3: how much it helps if the prediction comes true, how much it helps if it doesn't, and how much it costs. Also ask whether I can undo it. Don't give the scores for me. Run the program and show me the groups. Don't recommend investments or scare me.
```

**Just want to understand how it works without installing anything?** Read the [guide](https://inematds.github.io/vale-nos-dois-casos/guia/en/).
**Where can you download it?** There's no installer. The repository is at https://github.com/inematds/vale-nos-dois-casos.

---

## Technical setup

You need **Python 3.8 or later** and its standard library. The program runs locally without internet access or AI.

```bash
git clone https://github.com/inematds/vale-nos-dois-casos.git
cd vale-nos-dois-casos
python3 -m unittest discover -s tests
```

All 6 tests must pass. The test run should end with `OK`.

### Commands

The program replies in Portuguese; ask your AI to translate the output.

| Command | What it does |
|---|---|
| `python3 dois_casos.py exemplos/acoes.json` | shows the groups for the example |
| `cp exemplos/acoes.json minhas-acoes.json` | creates your list so you can change the names and scores |
| `python3 dois_casos.py minhas-acoes.json` | sorts your ideas into groups |

Exit code 0 means the groups are ready. Exit code 2 means the file has an error, and the program explains it.

### Files

| File | What it contains |
|---|---|
| `dois_casos.py` | the program |
| `exemplos/acoes.json` | 10 ideas we scored |
| `FONTES.md` | the 4 claims we checked, with links and dates |
| `tests/test_dois_casos.py` | 6 tests |

### How it decides

- If `se_nao_acontece` is greater than 0 and `custo` is 1 or less, choose faça agora (do it now). If the cost is 2 or 3, choose planeje (plan it).
- If `se_nao_acontece` is 0, choose espere o sinal (wait for a sign) if you can undo the action and the cost is 2 or less. Otherwise, choose não faça por medo (don't act out of fear).
- If both scores for how much the idea helps are 0, remove it from the list.
- Within each group, the program ranks ideas by adding the two scores for how much they help and subtracting the cost.

## The process from start to finish

1. 🧠 Write the prediction in one sentence and check who said it.
2. 🧠 List your ideas and score them. `cp exemplos/acoes.json minhas-acoes.json`
3. ⚙️ Sort the ideas into groups. `python3 dois_casos.py minhas-acoes.json`
4. 🧠 Do one thing from the first group today. For each idea that can wait, write down the sign you're waiting for.

🧠 you · ⚙️ program

## License

MIT. Free and open content from [INEMA.CLUB](https://inema.club).
