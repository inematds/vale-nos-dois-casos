# Vale nos Dois Casos

[![Vale nos Dois Casos](guia/assets/banner-es.jpg)](https://inematds.github.io/vale-nos-dois-casos/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Vale nos Dois Casos es un kit gratuito para quienes escucharon una predicción alarmante sobre 2027 y no saben qué hacer. Haz una lista de tus ideas, califícalas del 0 al 3 e indica si puedes deshacer cada una. El programa separa lo que puedes hacer ahora, lo que conviene planear, lo que puede esperar una señal y lo que solo harías por miedo. El kit también incluye cuatro afirmaciones verificadas en sus fuentes. No predice el futuro ni recomienda inversiones.

## 📖 Guía de uso

Guía completa (página de presentación y pasos): **https://inematds.github.io/vale-nos-dois-casos/guia/es/**

Para construirlo desde cero: [PLAYBOOK.es.md](PLAYBOOK.es.md)

## Para empezar, pega este pedido en tu IA

Abre Claude Code o Codex y pega lo siguiente:

```
Lee el repositorio https://github.com/inematds/vale-nos-dois-casos (el README, FONTES.md y dois_casos.py). Explícame con palabras sencillas cómo separa las ideas. No instales ni cambies nada hasta que te dé permiso. Después, pregúntame qué predicción me preocupa y ayúdame a distinguir los hechos, los relatos y las opiniones que contiene. Indica siempre la fuente y la fecha. Si no encuentras una fuente, dilo. Luego, pregúntame qué estoy pensando hacer. Para cada idea, pídeme que califique del 0 al 3 cuánto ayuda si la predicción se cumple, cuánto ayuda si no se cumple y cuánto cuesta. Pregúntame también si se puede deshacer. No califiques por mí. Ejecuta el programa y muéstrame los grupos. No me recomiendes inversiones ni me asustes.
```

**¿Solo quieres entenderlo, sin instalar nada?** Lee la [guía](https://inematds.github.io/vale-nos-dois-casos/guia/es/).
**¿Dónde lo descargas?** No hay instalador. El repositorio está en https://github.com/inematds/vale-nos-dois-casos.

---

## Instalación técnica

Requisito: **Python 3.8 o posterior**. Solo usa la biblioteca estándar. Se ejecuta en tu equipo sin internet ni IA.

```bash
git clone https://github.com/inematds/vale-nos-dois-casos.git
cd vale-nos-dois-casos
python3 -m unittest discover -s tests
```

Las 6 pruebas deben terminar con `OK` (correcto).

### Comandos

El programa responde en portugués; pídele a tu IA que traduzca la salida.

| Comando | Qué hace |
|---|---|
| `python3 dois_casos.py exemplos/acoes.json` | muestra los grupos del ejemplo |
| `cp exemplos/acoes.json minhas-acoes.json` | crea tu lista para que cambies los nombres y las calificaciones |
| `python3 dois_casos.py minhas-acoes.json` | separa tus ideas en grupos |

Código de salida 0: los grupos están listos. Código de salida 2: el archivo tiene un error y el programa te explica cuál es.

### Archivos

| Archivo | Qué contiene |
|---|---|
| `dois_casos.py` | el programa |
| `exemplos/acoes.json` | 10 ideas que ya calificamos |
| `FONTES.md` | las 4 afirmaciones verificadas, con su enlace y fecha |
| `tests/test_dois_casos.py` | 6 pruebas |

### Cómo decide

- Si `se_nao_acontece` es mayor que 0 y `custo` es de 0 o 1, hazlo ahora. Si el costo es de 2 o 3, planéalo.
- Si `se_nao_acontece` es igual a 0, espera la señal si puedes deshacer la acción y el costo es de 2 o menos. Si no se cumplen esas condiciones, no lo hagas por miedo.
- Si las dos calificaciones de cuánto ayuda son 0, quita la idea de la lista.
- Dentro de cada grupo, el programa ordena las ideas sumando las dos calificaciones de cuánto ayudan y restando el costo.

## El proceso, de principio a fin

1. 🧠 Escribe la predicción en una frase y verifica quién la hizo.
2. 🧠 Haz una lista de ideas y califícalas. `cp exemplos/acoes.json minhas-acoes.json`
3. ⚙️ Separa las ideas en grupos. `python3 dois_casos.py minhas-acoes.json`
4. 🧠 Pon en práctica hoy una idea del primer grupo. Junto a cada idea que dejes en espera, escribe qué señal vas a esperar.

🧠 tú · ⚙️ programa

## Licencia

MIT. Contenido abierto y gratuito de [INEMA.CLUB](https://inema.club).
