# Playbook: Vale nos Dois Casos

De la carpeta vacía al kit funcionando.

## Lo que vas a construir

Un programa que evalúa todas las ideas de preparación con el mismo criterio y distingue entre lo que vale la pena hacer y lo que surge solo del miedo.

```
previsão → fonte conferida → ideias com notas → régua única → grupos em ordem
```

## Antes de empezar

- Python 3.8 o una versión más reciente. Probado en Linux el 22/12/2026.
- Sin costo adicional. Si usas Claude Code o Codex, te sirve la suscripción que ya tienes.

## La estructura final

| Archivo | Para qué sirve |
|---|---|
| `README.md` | presentación y comandos |
| `PLAYBOOK.md` | este manual |
| `dois_casos.py` | el programa |
| `exemplos/acoes.json` | 10 ideas con las puntuaciones que les dimos |
| `FONTES.md` | las 4 afirmaciones verificadas, con enlace y fecha |
| `tests/test_dois_casos.py` | 6 pruebas |

## Paso 1: Crear la carpeta

Lo haces tú 🧠

```bash
mkdir -p vale-nos-dois-casos/tests vale-nos-dois-casos/exemplos
cd vale-nos-dois-casos
git init
```

Comprueba con `ls` que aparezcan las carpetas que creaste.

## Paso 2: Crear el archivo de ejemplo

Lo haces tú 🧠

Contenido de `exemplos/acoes.json`:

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

Comprueba con `ls exemplos` que aparezca acoes.json.

## Paso 3: Crear el programa

Lo hace Claude Code o Codex 🤖

Pega este pedido.

```
Crea dois_casos.py en Python puro. El programa lee un JSON con una lista de acciones. Cada acción tiene los campos nome, se_acontece, se_nao_acontece y custo (estos tres últimos son enteros de 0 a 3), y da_para_desfazer (true o false). Rechaza cualquier puntuación fuera del rango con un mensaje claro. Si se_nao_acontece > 0 y el costo es de hasta 1, usa el grupo “Faça agora” (Hazlo ahora). Si se_nao_acontece > 0 y el costo es mayor, usa “Planeje” (Planifica). Si ambas puntuaciones de utilidad son cero, usa “Tire da lista” (Sácalo de la lista). Si la acción solo ayuda cuando ocurre lo previsto, se puede deshacer y cuesta hasta 2, usa “Espere o sinal” (Espera la señal). Para el resto, usa “Não faça por medo” (No lo hagas por miedo). Ordena las acciones por la suma de las dos puntuaciones de utilidad menos el costo.
```

La versión terminada está en [`dois_casos.py`](dois_casos.py). Compárala con la tuya.

Comprueba con `python3 dois_casos.py --help` que aparezca la ayuda del programa.

## Paso 4: Crear las pruebas

Lo hace Claude Code o Codex 🤖

Copia [`tests/test_dois_casos.py`](tests/test_dois_casos.py) del repositorio a la carpeta `tests`. Son 6 pruebas. Si tu programa usa otros nombres de funciones, pídele a la IA que adapte el programa a las pruebas.

Comprueba que `python3 -m unittest discover -s tests` termine en `OK`.

## Paso 5: Ejecutar el programa

Lo hace el programa ⚙️

Ejecuta `python3 dois_casos.py exemplos/acoes.json` y comprueba que “Sacar todo o dinheiro do banco” (Retirar todo el dinero del banco) aparezca en “Não faça por medo” (No lo hagas por miedo).

## Programación de la ejecución

No hace falta programarlo. Puedes ejecutarlo cada vez que quieras tomar una decisión.

## Si algo falla

- **`tem de ser 0, 1, 2 ou 3` (debe ser 0, 1, 2 o 3).** La puntuación está entre comillas o fuera del rango. Escribe solo el número.
- **`da_para_desfazer tem de ser true ou false` (da_para_desfazer debe ser true o false).** En el JSON se escribe `true`, en inglés y sin comillas.

## Próximos pasos

- Cambia el pronóstico. Puedes usar uno sobre el empleo, el clima o la salud de la empresa.
- Cambia el criterio en la función `grupo` y ajusta también las pruebas.
