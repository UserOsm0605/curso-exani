# Curso EXANI-II

Curso de preparación para el EXANI-II, con lecciones, quizzes, simulacros, examen piloto, gimnasio de ejercicios y calculadora de puntaje UdeC.

**Página:** https://userosm0605.github.io/curso-exani/

Es una página estática. No usa cuentas, servidores ni servicios de IA. El avance se guarda en el dispositivo de cada persona, y después de abrirla una vez funciona sin internet. Desde el navegador del celular se puede instalar como app: en Android, menú ⋮ → «Instalar app»; en iPhone, Compartir → «Agregar a inicio».

## Cómo está organizado

| Carpeta o archivo | Qué es |
| --- | --- |
| `src/*.md` | Todo el contenido: lecciones, preguntas, ejercicios, tarjetas y lecturas. **Aquí se edita.** |
| `build.py` | Revisa el contenido y lo convierte de `src/` a `content/*.json`. |
| `index.html` | La aplicación (interfaz y lógica). |
| `build_sa.py` | Arma el sitio publicable en `docs/`: app, contenido, tipografías, íconos y modo sin internet. |
| `docs/` | El sitio que publica GitHub Pages. No se edita a mano: se genera. |
| `sa_assets/` | Tipografías (Figtree y Source Serif 4) e íconos de la app. |

## Cómo actualizar el curso

Solo se necesita Python 3, sin librerías extra.

```bash
python3 build.py          # revisa src/ y genera content/; si hay errores, los marca y no continúa
python3 build_sa.py docs  # genera el sitio en docs/
git add -A
git commit -m "Describe el cambio"
git push                  # GitHub Pages publica los cambios en uno o dos minutos
```

`build_sa.py` también deja en `out/` dos extras que no se suben: `curso-exani-web.zip` (el sitio comprimido) y `Curso-EXANI-II.html` (todo el curso en un archivo para abrirlo en una computadora sin internet).

## Formato del contenido (`src/*.md`)

Cada archivo es un módulo; el nombre antes del guion bajo indica cuál (`pm_mas.md` pertenece a `pm`).

```text
@topic pm9 | Título del tema
@sub Subárea
@desc Resumen de una línea.
@obj Lo que se aprende (una línea por objetivo).

## Subtítulo de la lección
Texto con **negritas**, _cursivas_, fracciones {3|4} y potencias x^{2}.

| Columna | Columna |
| dato | dato |

!tip Título del recuadro          (también: !nota !clave !salud !examen !error)
Contenido del recuadro.
!end

@ex Enunciado de un ejemplo resuelto.
> Paso 1
> Paso 2

@x n=25 tol=0                     (ejercicio de respuesta numérica)
Enunciado.
= Explicación.

@q                                (pregunta del quiz)
Enunciado.
+ Respuesta correcta
- Distractor
- Distractor
= Explicación que se muestra al contestar.

@f Concepto :: Definición          (tarjeta de memoria)
@r Idea clave para el repaso rápido.
```

Más opciones de `@q`:

- `@q r=1`: pregunta **reservada**. No sale en la práctica, solo en los simulacros, para que sigan teniendo preguntas nuevas.
- `@q p=id-lectura`: pregunta sobre una lectura definida con `@p id-lectura | Título | Nota` … `@endp`.
- `@q g=id-figura`: pregunta con figura definida con `@fig id-figura | Descripción` seguida de un `<svg viewBox="…">…</svg>` y `@endfig`.

Reglas importantes:

- **Agrega preguntas al final de cada tema; no las reordenes ni las borres de en medio.** Cada pregunta se identifica por su posición, y el avance guardado en los dispositivos depende de eso. Si una pregunta está mal, corrígela en su lugar.
- Los archivos nuevos de un módulo deben quedar después de los existentes en orden alfabético (por eso se llaman `pm_zsim2.md`, `cl_zsim3.md`, etc.).
- Los archivos `*_piloto.md` forman el examen piloto. No copies esas preguntas en otros archivos.

## Reportes de errores

Quien use el curso puede marcar una pregunta con error («Reportar un error»). Los reportes se guardan en su dispositivo, y desde **Ajustes → Errores reportados** puede mandarlos por WhatsApp. Cada reporte indica la pregunta (por ejemplo, `pm5.0` es la primera pregunta del tema `pm5`).

## Licencias

Las tipografías Figtree y Source Serif 4 se distribuyen con la SIL Open Font License 1.1 (ver `docs/fonts/` y `sa_assets/fonts/`).
