"""Write templates/topical-map.xlsx, with drop-down lists (needs openpyxl)."""

import os
import sys

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from topicalmap import model  # noqa: E402

LAST_ROW = 500
WIDE = {"title", "owner_query", "query_network", "reason", "url", "entities", "attributes",
        "questions", "unique_input", "links_to", "metrics"}

# One line per column: English, Portuguese, Spanish.
HELP = {
    "id": ("Short name in lower case with hyphens", "Nome curto em minúsculas com hífens", "Nombre corto en minúsculas con guiones"),
    "title": ("Name of the page or topic", "Nome da página ou do tema", "Nombre de la página o del tema"),
    "type": ("Level in the map", "Nível no mapa", "Nivel en el mapa"),
    "section": ("core carries the business, outer supports it", "core carrega o negócio, outer apoia", "core sostiene el negocio, outer lo apoya"),
    "parent": ("id of the page above. Empty at the top", "id da página acima. Vazio no topo", "id de la página superior. Vacío arriba"),
    "owner_query": ("The one query this page owns", "A busca de que esta página é dona", "La búsqueda de la que esta página es dueña"),
    "query_network": ("Other queries, separated by |", "Outras buscas, separadas por |", "Otras búsquedas, separadas por |"),
    "intent": ("Goal of the search", "Objetivo da busca", "Objetivo de la búsqueda"),
    "decision": ("create, keep and improve are pages. merge, section and skip are not", "create, keep e improve são páginas. merge, section e skip não são", "create, keep e improve son páginas. merge, section y skip no lo son"),
    "reason": ("Why. Mandatory for merge, section and skip", "Por quê. Obrigatório em merge, section e skip", "Por qué. Obligatorio en merge, section y skip"),
    "target": ("Page that absorbs this topic (merge and section)", "Página que absorve o tema (merge e section)", "Página que absorbe el tema (merge y section)"),
    "url": ("Address, when it exists", "Endereço, quando existe", "Dirección, cuando existe"),
    "status": ("Production stage", "Etapa da produção", "Etapa de producción"),
    "priority": ("1 is first, 5 is last", "1 é a primeira, 5 é a última", "1 es la primera, 5 es la última"),
    "business_value": ("Value for the business", "Valor para o negócio", "Valor para el negocio"),
    "entities": ("People, places, products and concepts, separated by |", "Pessoas, lugares, produtos e conceitos, separados por |", "Personas, lugares, productos y conceptos, separados por |"),
    "attributes": ("Facts the page must state, separated by |", "Fatos que a página precisa dizer, separados por |", "Datos que la página debe decir, separados por |"),
    "questions": ("Questions the page answers, separated by |", "Perguntas que a página responde, separadas por |", "Preguntas que la página responde, separadas por |"),
    "unique_input": ("What you have that the current results do not", "O que você tem e os resultados atuais não têm", "Lo que usted tiene y los resultados actuales no"),
    "links_to": ("id: reason, separated by |", "id: motivo, separados por |", "id: motivo, separados por |"),
    "metrics": ("Optional. JSON list with name, value, source, date and origin", "Opcional. Lista JSON com name, value, source, date e origin", "Opcional. Lista JSON con name, value, source, date y origin"),
}
STEPS = (
    ("How to use", "Como usar", "Cómo usar"),
    ("Fill in the sheet map, one topic per line. The two lines already there are an example.",
     "Preencha a aba map, um tema por linha. As duas linhas que já estão lá são um exemplo.",
     "Complete la hoja map, un tema por línea. Las dos líneas que ya están son un ejemplo."),
    ("Keep the names of the columns. The converter depends on them.",
     "Mantenha os nomes das colunas. O conversor depende deles.",
     "Mantenga los nombres de las columnas. El conversor depende de ellos."),
    ("Export the sheet map as CSV UTF-8 and run: python -m topicalmap convert map.csv -o map.json",
     "Exporte a aba map como CSV UTF-8 e rode: python -m topicalmap convert map.csv -o map.json",
     "Exporte la hoja map como CSV UTF-8 y ejecute: python -m topicalmap convert map.csv -o map.json"),
    ("Fill in the TODO fields of the header and run: python -m topicalmap validate map.json",
     "Preencha os campos TODO do cabeçalho e rode: python -m topicalmap validate map.json",
     "Complete los campos TODO del encabezado y ejecute: python -m topicalmap validate map.json"),
)

assert set(HELP) == set(model.CSV_FIELDS)

book = Workbook()
sheet = book.active
sheet.title = "map"
navy, white = PatternFill("solid", fgColor="1F3A5F"), Font(bold=True, color="FFFFFF")
wrap = Alignment(wrap_text=True, vertical="top")
for row in model.csv.reader(model.io.StringIO(model.to_csv(model.blank()))):
    sheet.append([int(c) if c.isdigit() else c or None for c in row])
for index, field in enumerate(model.CSV_FIELDS, 1):
    letter = get_column_letter(index)
    head = sheet.cell(1, index)
    head.fill, head.font = navy, white
    sheet.column_dimensions[letter].width = 38 if field in WIDE else 17
    for row in (2, 3):
        sheet.cell(row, index).alignment = wrap
    rule = None
    if field in model.ENUMS:
        rule = DataValidation(type="list", formula1='"%s"' % ",".join(model.ENUMS[field]), allow_blank=True)
        rule.error = "Choose one of: " + ", ".join(model.ENUMS[field])
    elif field == "priority":
        rule = DataValidation(type="whole", operator="between", formula1="1", formula2="5", allow_blank=True)
        rule.error = "Whole number from 1 to 5"
    if rule:
        rule.errorTitle, rule.showErrorMessage = "topical map", True
        sheet.add_data_validation(rule)
        rule.add("%s2:%s%d" % (letter, letter, LAST_ROW))
sheet.freeze_panes = "C2"
sheet.auto_filter.ref = "A1:%s%d" % (get_column_letter(len(model.CSV_FIELDS)), LAST_ROW)

guide = book.create_sheet("guide")
guide.append(["", "English", "Português (Brasil)", "Español"])
for number, step in enumerate(STEPS):
    guide.append([number or None, *step])
guide.append([])
for field in model.CSV_FIELDS:
    guide.append([field, *HELP[field]])
for letter, width in zip("ABCD", (18, 58, 58, 58)):
    guide.column_dimensions[letter].width = width
for row in guide.iter_rows():
    for cell in row:
        cell.alignment = wrap
for cell in guide[1]:
    cell.fill, cell.font = navy, white
for cell in guide["A"][1:] + guide[2][1:]:
    cell.font = Font(bold=True)
guide.freeze_panes = "B2"

book.properties.creator = "Lucas Ferraz"
book.properties.title = "Topical map template for SEO and GEO"
book.save(os.path.join(ROOT, "templates", "topical-map.xlsx"))
print("written: templates/topical-map.xlsx")
