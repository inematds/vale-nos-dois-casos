# Vale nos Dois Casos

[![Vale nos Dois Casos](guia/assets/banner-es.jpg)](https://inematds.github.io/vale-nos-dois-casos/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Vale nos Dois Casos es un kit gratuito para quienes escucharon una predicción alarmante sobre 2027 y no saben qué hacer. Haz una lista de ideas, califícalas del 0 al 3 e indica si puedes deshacer cada una. El programa las separa en cinco grupos: lo que puedes hacer ahora, lo que conviene planear, lo que puede esperar una señal, lo que surge solo del miedo y lo que puedes sacar de la lista. El kit también incluye cuatro afirmaciones verificadas en sus fuentes. El kit no predice el futuro ni recomienda inversiones.

## 📖 Guía de uso

La guía completa incluye la página de presentación y el paso a paso. **https://inematds.github.io/vale-nos-dois-casos/guia/es/**

Para construirlo desde cero, consulta [PLAYBOOK.es.md](PLAYBOOK.es.md).

## Para empezar, pega esta solicitud en tu IA

Abre Claude Code o Codex y pega lo siguiente.

```
Lee el repositorio https://github.com/inematds/vale-nos-dois-casos (el README, FONTES.es.md y dois_casos.py). Explícame con palabras sencillas cómo el programa separa las ideas. No instales ni cambies nada hasta que te dé permiso. Después, pregúntame qué predicción me preocupa y ayúdame a distinguir qué partes son hechos, relatos u opiniones. Indica siempre la fuente y la fecha. Si no encuentras una fuente, dímelo. Luego pregúntame qué estoy pensando hacer y pídeme que califique cada idea del 0 al 3 según cuánto ayuda si se cumple la predicción, cuánto ayuda si no se cumple y cuánto cuesta. Pregúntame también si se puede deshacer. No pongas las calificaciones por mí. Ejecuta el programa y muéstrame los grupos. No me recomiendes inversiones ni me asustes.
```

**¿No tienes Claude Code ni Codex?** Pueden requerir una suscripción. La [guía](https://inematds.github.io/vale-nos-dois-casos/guia/es/) tiene un formulario para probar tus ideas en la misma página, gratis y sin instalar nada.
**¿Dónde lo descargas?** No hay instalador. El repositorio está en https://github.com/inematds/vale-nos-dois-casos.

## Cuánto cuesta

La guía, el kit y la ficha de la guía son gratis. El programa funciona en tu computadora, sin cuenta y sin cobro por uso. Solo paga quien quiera ayuda de Claude Code o de Codex, que pueden requerir una suscripción: revisa el precio en el sitio oficial.

- **🧠 IA:** Opcional. Lee el kit, lo explica, te ayuda a revisar la predicción, te pregunta tus puntajes y ejecuta el programa. La conversación consume el límite de tu plan.
- **⚙️ Programa, sin IA:** El programa en Python y la ficha de la guía separan las ideas en grupos. No llaman a ninguna IA y no gastan nada.

## Qué incluye el kit

Este kit te ayuda a decidir con calma ante una predicción que asusta y a empezar por lo que vale la pena aunque no pase nada. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Programa que agrupa las ideas](dois_casos.py)**: lee tus puntajes, aplica la misma regla a todas las ideas y muestra la lista en hasta cinco grupos, en orden.
- **[Lista de ejemplo con 11 ideas](exemplos/acoes.json)**: trae ideas que ya tienen puntajes, desde la contraseña repetida hasta el generador, para que las copies y las cambies por las tuyas.
- **[Cuatro noticias verificadas](FONTES.es.md)**: muestra lo que circula, lo que dice la fuente y una etiqueta: confirmado o a medias. Incluye los enlaces.

**Qué más incluye**

- **[Playbook para construirlo desde cero](PLAYBOOK.es.md)**: enseña a armar el kit en cinco pasos, con una instrucción lista para la IA y una verificación en cada paso.
- **[Siete pruebas automáticas](tests/test_dois_casos.py)**: comprueba que el programa separe bien los grupos, mantenga el orden y rechace un puntaje incorrecto o una lista vacía.

---

## Instalación técnica

Necesitas **Python 3.8 o una versión más reciente**. El programa solo usa la biblioteca estándar. Se ejecuta en tu equipo, sin internet ni IA.

```bash
git clone https://github.com/inematds/vale-nos-dois-casos.git
cd vale-nos-dois-casos
python3 -m unittest discover -s tests
```

Al terminar las 7 pruebas, debe aparecer `OK` (todo correcto).

### Comandos

El programa responde en portugués; pídele a tu IA que traduzca la salida.

| Comando | Qué hace |
|---|---|
| `python3 dois_casos.py exemplos/acoes.json` | muestra los grupos del ejemplo |
| `cp exemplos/acoes.json minhas-acoes.json` | crea tu lista para que cambies los nombres y las calificaciones |
| `python3 dois_casos.py minhas-acoes.json` | separa tus ideas |

El código de salida 0 indica que los grupos están listos. El código de salida 2 indica que hay un error en el archivo y el programa muestra la explicación.

### Archivos

| Archivo | Qué contiene |
|---|---|
| `dois_casos.py` | el programa |
| `exemplos/acoes.json` | 11 ideas con nuestras calificaciones |
| `FONTES.es.md` | las 4 afirmaciones verificadas, con enlace y fecha |
| `tests/test_dois_casos.py` | 7 pruebas |

### Cómo decide el programa

- Si `se_acontece` es igual a 0, saca la idea de la lista. Esa idea no te ayuda a prepararte. Si te sirve por otro motivo, decide por separado.
- Si ambas calificaciones de ayuda son mayores que 0 y `custo` es de 0 o 1, hazlo ahora. Si el costo es de 2 o 3, planéalo.
- Si solo ayuda cuando se cumple la predicción, espera una señal siempre que puedas deshacerlo y el costo sea de 2 o menos. Si no cumple esas condiciones, no lo hagas por miedo.
- Dentro de cada grupo, el programa ordena las ideas por la suma de las dos calificaciones de ayuda menos el costo.

## El proceso, de principio a fin

1. 🧠 Escribe la predicción en una frase y verifica quién la dijo.
2. 🧠 Haz una lista de tus ideas y califícalas. `cp exemplos/acoes.json minhas-acoes.json`
3. ⚙️ Separa las ideas en grupos. `python3 dois_casos.py minhas-acoes.json`
4. 🧠 Haz hoy una de las ideas del primer grupo. Junto a cada idea que dejarás en espera, anota qué señal vas a esperar.

🧠 tú · ⚙️ programa

## Licencia

MIT. Contenido abierto y gratuito de [INEMA.CLUB](https://inema.club).
