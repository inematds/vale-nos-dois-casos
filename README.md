# Vale nos Dois Casos

[![Vale nos Dois Casos](guia/assets/banner.jpg)](https://inematds.github.io/vale-nos-dois-casos/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

O Vale nos Dois Casos é um kit gratuito para quem ouviu uma previsão assustadora sobre 2027 e não sabe o que fazer. Você lista as ideias, dá notas de 0 a 3 e diz se dá para desfazer cada uma. O programa separa o que fazer agora, o que planejar, o que pode esperar um sinal e o que é só medo. O kit traz também quatro afirmações conferidas na fonte. Ele não prevê o futuro e não indica investimento.

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/vale-nos-dois-casos/guia/**

Construir do zero: [PLAYBOOK.md](PLAYBOOK.md)

## Para começar: cole este pedido na sua IA

Abra o Claude Code ou o Codex e cole:

```
Leia o repositório https://github.com/inematds/vale-nos-dois-casos (o README, o FONTES.md e o dois_casos.py). Me explique em linguagem simples como ele separa as ideias. Não instale nem mude nada antes do meu sim. Depois me pergunte qual previsão me preocupa e ajude a separar o que nela é fato, relato ou opinião, sempre com a fonte e a data; se não achar fonte, diga que não achou. Então me pergunte o que estou pensando em fazer e, para cada ideia, peça as notas de 0 a 3: quanto ajuda se acontecer, quanto ajuda se não acontecer, quanto custa; e se dá para desfazer. Não dê a nota por mim. Rode o programa e me mostre os grupos. Não indique investimento nem me assuste.
```

**Quer só entender, sem instalar?** Leia o [guia](https://inematds.github.io/vale-nos-dois-casos/guia/).
**Onde baixar?** Não há instalador. O repositório é https://github.com/inematds/vale-nos-dois-casos.

---

## Instalação técnica

Pré-requisito: **Python 3.8 ou mais novo**, só com a biblioteca padrão. Roda local, sem internet e sem IA.

```bash
git clone https://github.com/inematds/vale-nos-dois-casos.git
cd vale-nos-dois-casos
python3 -m unittest discover -s tests
```

Os 6 testes têm de terminar em `OK`.

### Comandos

| Comando | O que faz |
|---|---|
| `python3 dois_casos.py exemplos/acoes.json` | mostra os grupos do exemplo |
| `cp exemplos/acoes.json minhas-acoes.json` | cria a sua lista; troque os nomes e as notas |
| `python3 dois_casos.py minhas-acoes.json` | separa as suas ideias |

Saída 0: grupos prontos. Saída 2: arquivo com erro, com a explicação.

### Arquivos

| Arquivo | O que tem |
|---|---|
| `dois_casos.py` | o programa |
| `exemplos/acoes.json` | 10 ideias com notas nossas |
| `FONTES.md` | as 4 afirmações conferidas, com link e data |
| `tests/test_dois_casos.py` | 6 testes |

### Como ele decide

- `se_nao_acontece` maior que 0 e `custo` até 1: faça agora. Custo 2 ou 3: planeje.
- `se_nao_acontece` igual a 0: espere o sinal, se der para desfazer e o custo for até 2. Senão, não faça por medo.
- As duas notas de ajuda iguais a 0: tire da lista.
- Dentro do grupo, a ordem é a soma das ajudas menos o custo.

## O processo, do início ao fim

1. 🧠 Escreva a previsão em uma frase e confira quem disse.
2. 🧠 Liste as ideias e dê as notas. `cp exemplos/acoes.json minhas-acoes.json`
3. ⚙️ Separe em grupos. `python3 dois_casos.py minhas-acoes.json`
4. 🧠 Faça uma do primeiro grupo hoje. Escreva o sinal ao lado das que esperam.

🧠 você · ⚙️ programa

## Licença

MIT. Conteúdo aberto e gratuito do [INEMA.CLUB](https://inema.club).
