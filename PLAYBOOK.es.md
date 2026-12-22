# Playbook: Vale nos Dois Casos

De una carpeta vacía al kit en funcionamiento.

## Lo que vas a construir

Un programa que aplica el mismo criterio a todas las ideas de preparación y separa lo que vale la pena hacer de lo que harías solo por miedo.

```
predicción → fuente verificada → ideas con puntaje → una sola regla → grupos en orden
```

## Antes de empezar

- Python 3.8 o posterior. Probado en Linux el 22/12/2026.
- Costo: ninguno. Si usas Claude Code o Codex, te sirve la suscripción que ya tienes.

## La estructura final

| Archivo | Para qué sirve |
|---|---|
| `README.es.md` | presentación y comandos |
| `PLAYBOOK.es.md` | este manual |
| `dois_casos.py` | el programa |
| `exemplos/acoes.json` | 11 ideas con los puntajes que les dimos |
| `FONTES.es.md` | las 4 afirmaciones verificadas, con enlace y fecha |
| `tests/test_dois_casos.py` | 7 pruebas |

## Paso 1: Crear la carpeta

Quién lo hace: 🧠 tú

```bash
mkdir -p vale-nos-dois-casos/tests vale-nos-dois-casos/exemplos
cd vale-nos-dois-casos
git init
```

Verificación: `ls` → aparecen las carpetas que creaste.

## Paso 2: Crear el archivo de ejemplo

Quién lo hace: 🧠 tú

Contenido de `exemplos/acoes.json`:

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

Verificación: `ls exemplos` → aparece acoes.json.

## Paso 3: Crear el programa

Quién lo hace: 🤖 Claude Code o Codex

Pega esta instrucción:

```
Crea dois_casos.py en Python puro. El programa lee un JSON con una lista de acciones. Los campos son nome, se_acontece, se_nao_acontece y custo (estos últimos tres son enteros de 0 a 3), y da_para_desfazer (true o false). Rechaza cualquier puntaje fuera del rango y muestra un mensaje claro. Aplica estas reglas en orden y muestra los nombres de los grupos en portugués: si se_acontece es igual a 0, usa «Tire da lista» (Quita de la lista). Si ambos puntajes de ayuda son mayores que 0 y el costo es de hasta 1, usa «Faça agora» (Hazlo ahora). Si ambos puntajes de ayuda son mayores que 0 y el costo supera 1, usa «Planeje» (Planifica). Si la acción solo ayuda cuando ocurre lo previsto, se puede deshacer y cuesta hasta 2, usa «Espere o sinal» (Espera la señal). Para el resto, usa «Não faça por medo» (No lo hagas por miedo). Ordena las acciones por la suma de los dos puntajes de ayuda menos el costo.
```

La versión lista para usar está en [`dois_casos.py`](dois_casos.py). Compárala con la tuya.

Verificación: `python3 dois_casos.py --help` → muestra la ayuda del programa.

## Paso 4: Crear las pruebas

Quién lo hace: 🤖 Claude Code o Codex

Copia [`tests/test_dois_casos.py`](tests/test_dois_casos.py) del repositorio a la carpeta `tests`. Son 7 pruebas. Si tu programa usa otros nombres de funciones, pídele a la IA que ajuste el programa y deje las pruebas como están.

Verificación: `python3 -m unittest discover -s tests` → termina con `OK`.

## Paso 5: Ejecutar el programa

Quién lo hace: ⚙️ el programa

Verificación: `python3 dois_casos.py exemplos/acoes.json` → “Sacar todo o dinheiro do banco” (Retirar todo el dinero del banco) aparece en “Não faça por medo” (No lo hagas por miedo).

## Programación de la ejecución

No hace falta. Ejecuta el programa cuando quieras tomar una decisión.

## Si algo sale mal

- **`tem de ser 0, 1, 2 ou 3` (debe ser 0, 1, 2 o 3):** El puntaje está entre comillas o fuera del rango. Escribe solo el número.
- **`da_para_desfazer tem de ser true ou false` (da_para_desfazer debe ser true o false):** En el JSON se escribe `true`, en inglés y sin comillas.

## Próximos pasos

- Prueba con otra previsión sobre el empleo, el clima o la situación de la empresa.
- Cambia el criterio en la función `grupo` y ajusta también las pruebas.
