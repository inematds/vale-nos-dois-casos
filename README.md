# Vale nos Dois Casos

[![Vale nos Dois Casos](guia/assets/banner.jpg)](https://inematds.github.io/vale-nos-dois-casos/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

O Vale nos Dois Casos é um kit gratuito para quem ouviu uma previsão assustadora sobre 2027 e não sabe o que fazer. Você lista as ideias, dá notas de 0 a 3 e diz se dá para desfazer cada uma. O programa separa em cinco grupos: o que fazer agora, o que planejar, o que pode esperar um sinal, o que é só medo e o que sai da lista. O kit traz também quatro afirmações conferidas na fonte. Ele não prevê o futuro e não indica investimento.

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/vale-nos-dois-casos/guia/**

Construir do zero: [PLAYBOOK.md](PLAYBOOK.md)

## Para começar: cole este pedido na sua IA

Abra o Claude Code ou o Codex e cole:

```
Leia o repositório https://github.com/inematds/vale-nos-dois-casos (o README, o FONTES.md e o dois_casos.py). Me explique em linguagem simples como ele separa as ideias. Não instale nem mude nada antes do meu sim. Depois me pergunte qual previsão me preocupa e ajude a separar o que nela é fato, relato ou opinião, sempre com a fonte e a data; se não achar fonte, diga que não achou. Então me pergunte o que estou pensando em fazer e, para cada ideia, peça as notas de 0 a 3: quanto ajuda se acontecer, quanto ajuda se não acontecer, quanto custa; e se dá para desfazer. Não dê a nota por mim. Rode o programa e me mostre os grupos. Não indique investimento nem me assuste.
```

**Não tem o Claude Code nem o Codex?** Eles podem exigir assinatura. O [guia](https://inematds.github.io/vale-nos-dois-casos/guia/) tem uma ficha para testar as suas ideias na própria página, grátis e sem instalar nada.
**Onde baixar?** Não há instalador. O repositório é https://github.com/inematds/vale-nos-dois-casos.

## Quanto custa

O guia, o kit e a ficha do guia são grátis. O programa roda no seu computador, sem conta e sem cobrança por uso. Só paga quem quiser ajuda do Claude Code ou do Codex, que podem exigir assinatura: confira o preço no site oficial.

- **🧠 IA:** Opcional. Lê o kit, explica, ajuda a conferir a previsão, pergunta as suas notas e roda o programa. A conversa gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** O programa em Python e a ficha do guia separam as ideias em grupos. Não chamam IA e não gastam nada.

## O que vem no kit

Este kit serve para você decidir com calma diante de uma previsão assustadora e começar pelo que vale a pena mesmo se nada acontecer. Para isso, você recebe:

**As peças principais**

- **[Programa que separa as ideias](dois_casos.py)**: lê as suas notas, aplica a mesma regra a todas as ideias e mostra a lista em até cinco grupos, em ordem.
- **[Lista de exemplo com 11 ideias](exemplos/acoes.json)**: traz ideias já com notas, da senha repetida ao gerador, para você copiar e trocar pelas suas.
- **[Quatro notícias conferidas](FONTES.md)**: mostra o que circula, o que a fonte diz e um selo: confirmado ou pela metade. Traz os links.

**O que vem junto**

- **[Playbook para construir do zero](PLAYBOOK.md)**: ensina a montar o kit em cinco passos, com um pedido pronto para a IA e uma conferência em cada passo.
- **[Sete testes automáticos](tests/test_dois_casos.py)**: confere se o programa separa os grupos certo, mantém a ordem e recusa nota errada ou lista vazia.

---

## Instalação técnica

Pré-requisito: **Python 3.8 ou mais novo**, só com a biblioteca padrão. Roda local, sem internet e sem IA.

```bash
git clone https://github.com/inematds/vale-nos-dois-casos.git
cd vale-nos-dois-casos
python3 -m unittest discover -s tests
```

Os 7 testes têm de terminar em `OK`.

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
| `exemplos/acoes.json` | 11 ideias com notas nossas |
| `FONTES.md` | as 4 afirmações conferidas, com link e data |
| `tests/test_dois_casos.py` | 7 testes |

### Como ele decide

- `se_acontece` igual a 0: tire da lista. Não serve de preparo; se for bom por outro motivo, decida à parte.
- As duas ajudas maiores que 0 e `custo` até 1: faça agora. Custo 2 ou 3: planeje.
- Só ajuda se acontecer: espere o sinal, se der para desfazer e o custo for até 2. Senão, não faça por medo.
- Dentro do grupo, a ordem é a soma das ajudas menos o custo.

## O processo, do início ao fim

1. 🧠 Escreva a previsão em uma frase e confira quem disse.
2. 🧠 Liste as ideias e dê as notas. `cp exemplos/acoes.json minhas-acoes.json`
3. ⚙️ Separe em grupos. `python3 dois_casos.py minhas-acoes.json`
4. 🧠 Faça uma do primeiro grupo hoje. Escreva o sinal ao lado das que esperam.

🧠 você · ⚙️ programa

## Licença

MIT. Conteúdo aberto e gratuito do [INEMA.CLUB](https://inema.club).
