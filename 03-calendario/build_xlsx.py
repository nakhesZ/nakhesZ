#!/usr/bin/env python3
"""Calendari visual de continguts @consegundas (xlsx, només blaus)."""
import sys, datetime as D
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.utils import get_column_letter as L

OUT = sys.argv[1]
F = "Arial"
NAVY, DARK, MID, BLUE, SKY, PALE, ICE, WHITE, GREY = "071733", "0B2A66", "1F5BFF", "3D7BFF", "9DBCFF", "D6E3FF", "F2F6FF", "FFFFFF", "5B6B8C"
fill = lambda c: PatternFill("solid", start_color=c, end_color=c)
thin = Side(style="thin", color="C9D7F5")
box = Border(left=thin, right=thin, top=thin, bottom=thin)
center = Alignment(horizontal="center", vertical="center", wrap_text=True)
left = Alignment(horizontal="left", vertical="center", wrap_text=True)

# Seccions: (nom curt, color de fons, color de text)
SEC = {
    "DL": ("Barra difícil", NAVY, WHITE),
    "DT": ("Com es fa una rima", MID, WHITE),
    "DC": ("Cançó o artista", BLUE, WHITE),
    "DJ": ("Notícia", SKY, NAVY),
    "DV": ("El teu tema", PALE, NAVY),
}
DIES = [("DL", "Dilluns"), ("DT", "Dimarts"), ("DC", "Dimecres"), ("DJ", "Dijous"), ("DV", "Divendres")]
TEC = ["Consonant i assonant", "Rima apariada (AABB)", "Rima encreuada (ABAB)", "Rima abraçada (ABBA)",
       "Rima interna", "Rima multisil·làbica", "Doble sentit"]
MESOS = {1: "gener", 2: "febrer", 3: "març"}

def video(w, k):
    if w == 0:
        return {"DL": "5 rimes seguides en -al (Delaossa, «Limón y sal») + presentació del compte",
                "DT": "Rima o no rima? Consonant i assonant amb exemples meus",
                "DC": "Delaossa no es deia Delaossa",
                "DJ": "3 cites de rap en directe (comprovar les dates el mateix dia)",
                "DV": "Envia'm el teu tema (crida a la comunitat)"}[k]
    if k == "DL": return "Barra difícil d'un artista (per triar, p. ex. Hoke)"
    if k == "DT": return f"Com es fa: {TEC[w].lower()}"
    if k == "DC":
        return ("Història d'un artista (per triar, p. ex. Hard GZ)" if w % 2 == 1
                else "Què vol dir una cançó (per triar, p. ex. Delaossa)")
    if k == "DJ": return "Notícia de la setmana (es tria el mateix dia)"
    if w == 1: return "Escolto el tema d'algú del meu entorn (amb permís)"
    if w == 6: return "Escolto el tema d'un seguidor + resum de les 7 setmanes"
    return "Escolto el tema d'un seguidor (amb permís)"

DUR1 = {"DL": "30 s", "DT": "33 s", "DC": "30 s", "DJ": "20 s", "DV": "25 s"}
start = D.date(2027, 1, 25)
rows = []
for w in range(7):
    for i, (k, dia) in enumerate(DIES):
        d = start + D.timedelta(weeks=w, days=i)
        rows.append(dict(w=w + 1, d=d, k=k, dia=dia, v=video(w, k),
                         tec=TEC[w] if k == "DT" else "",
                         dur=DUR1[k] if w == 0 else "20 a 40 s",
                         perm="Sí, per escrit" if k == "DV" else "No cal"))

wb = Workbook()

# ================= FULL 1: CALENDARI =================
ws = wb.active
ws.title = "Calendari"
ws.sheet_view.showGridLines = False
HEAD = ["Núm.", "Setm.", "Data", "Dia", "Secció", "Vídeo", "Tècnica (dimarts)", "Durada", "Permís del seguidor",
        "Estat", "Visualitzacions", "M'agrada", "Comentaris", "Compartits", "Desats", "Seguidors nous", "Interacció"]
WID = [7, 7, 12, 11, 20, 52, 22, 11, 16, 13, 15, 11, 12, 12, 9, 13, 12]
NC = len(HEAD)
for i, wdt in enumerate(WID, 1):
    ws.column_dimensions[L(i)].width = wdt

ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=NC)
c = ws.cell(1, 1, "@consegundas   Calendari de continguts")
c.font = Font(name=F, size=20, bold=True, color=WHITE); c.fill = fill(NAVY); c.alignment = Alignment(vertical="center", indent=1)
ws.row_dimensions[1].height = 44
ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=NC)
c = ws.cell(2, 1, "Del 25 de gener al 12 de març de 2027. 5 vídeos a la setmana, 35 en total. TikTok i Instagram, en castellà.")
c.font = Font(name=F, size=11, color=WHITE); c.fill = fill(DARK); c.alignment = Alignment(vertical="center", indent=1)
ws.row_dimensions[2].height = 26

# Llegenda d'ús
ws.merge_cells(start_row=4, start_column=1, end_row=4, end_column=NC)
c = ws.cell(4, 1, "Com s'omple: a «Estat» tria una opció del desplegable. Les columnes blanques de la dreta s'omplen amb les estadístiques de cada vídeo; «Interacció» es calcula sola.")
c.font = Font(name=F, size=10, italic=True, color=GREY); c.alignment = Alignment(vertical="center", indent=1, wrap_text=True)
ws.row_dimensions[4].height = 30

HR = 6
for i, h in enumerate(HEAD, 1):
    c = ws.cell(HR, i, h)
    kpi = i >= 11
    c.font = Font(name=F, size=10, bold=True, color=WHITE)
    c.fill = fill(BLUE if kpi else NAVY); c.alignment = center; c.border = box
ws.row_dimensions[HR].height = 34
ws.freeze_panes = ws.cell(HR + 1, 6)

r = HR + 1
data_rows = []
for wk in range(1, 8):
    wr = [x for x in rows if x["w"] == wk]
    d0, d1 = wr[0]["d"], wr[-1]["d"]
    if d0.month == d1.month:
        txt = f"SETMANA {wk}   Del {d0.day} al {d1.day} de {MESOS[d0.month]}"
    else:
        txt = f"SETMANA {wk}   Del {d0.day} de {MESOS[d0.month]} al {d1.day} de {MESOS[d1.month]}"
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=NC)
    c = ws.cell(r, 1, txt)
    c.font = Font(name=F, size=11, bold=True, color=NAVY); c.fill = fill(PALE); c.alignment = Alignment(vertical="center", indent=1)
    ws.row_dimensions[r].height = 24
    r += 1
    for n, x in enumerate(wr):
        num = (wk - 1) * 5 + n + 1
        vals = [num, wk, x["d"], x["dia"], SEC[x["k"]][0], x["v"], x["tec"], x["dur"], x["perm"], "Per gravar"]
        band = ICE if n % 2 else WHITE
        for i, v in enumerate(vals, 1):
            c = ws.cell(r, i, v)
            c.font = Font(name=F, size=10, color=NAVY); c.border = box
            c.alignment = left if i in (6, 7) else center
            c.fill = fill(band)
        ws.cell(r, 3).number_format = "dd/mm/yyyy"
        nom, bg, fg = SEC[x["k"]]
        sc = ws.cell(r, 5); sc.fill = fill(bg); sc.font = Font(name=F, size=10, bold=True, color=fg)
        for i in range(11, 17):
            c = ws.cell(r, i); c.fill = fill(WHITE); c.border = box; c.alignment = center
            c.font = Font(name=F, size=10, color=NAVY); c.number_format = "#,##0"
        q = ws.cell(r, 17, f'=IFERROR((L{r}+M{r}+N{r}+O{r})/K{r},"")')
        q.number_format = "0.0%"; q.alignment = center; q.border = box; q.fill = fill(ICE)
        q.font = Font(name=F, size=10, bold=True, color=MID)
        ws.row_dimensions[r].height = 30
        data_rows.append(r)
        r += 1

first, last = data_rows[0], data_rows[-1]
dv = DataValidation(type="list", formula1='"Per gravar,Gravat,Editat,Publicat"', allow_blank=True)
dv.error = "Tria una opció de la llista"; dv.errorTitle = "Estat"
ws.add_data_validation(dv)
dv.add(f"J{first}:J{last}")
est = f"J{first}:J{last}"
ws.conditional_formatting.add(est, CellIsRule(operator="equal", formula=['"Publicat"'], fill=fill(NAVY), font=Font(name=F, bold=True, color=WHITE)))
ws.conditional_formatting.add(est, CellIsRule(operator="equal", formula=['"Editat"'], fill=fill(MID), font=Font(name=F, bold=True, color=WHITE)))
ws.conditional_formatting.add(est, CellIsRule(operator="equal", formula=['"Gravat"'], fill=fill(SKY), font=Font(name=F, bold=True, color=NAVY)))

nr = last + 2
ws.merge_cells(start_row=nr, start_column=1, end_row=nr, end_column=NC)
c = ws.cell(nr, 1, "Interacció = (m'agrada + comentaris + compartits + desats) / visualitzacions. Fórmula pròpia per comparar vídeos entre ells.")
c.font = Font(name=F, size=9, italic=True, color=GREY)

# ================= FULL 2: SETMANA TIPUS (VISUAL) =================
v = wb.create_sheet("Vista setmanal")
v.sheet_view.showGridLines = False
v.column_dimensions["A"].width = 16
for i in range(2, 7):
    v.column_dimensions[L(i)].width = 30
v.merge_cells("A1:F1")
c = v["A1"]; c.value = "@consegundas   Les 7 setmanes d'un cop d'ull"
c.font = Font(name=F, size=20, bold=True, color=WHITE); c.fill = fill(NAVY); c.alignment = Alignment(vertical="center", indent=1)
v.row_dimensions[1].height = 44
v.merge_cells("A2:F2")
c = v["A2"]; c.value = "Cada dia té una secció fixa. El color de cada casella indica la secció."
c.font = Font(name=F, size=11, color=WHITE); c.fill = fill(DARK); c.alignment = Alignment(vertical="center", indent=1)
v.row_dimensions[2].height = 26
v.cell(4, 1, "").fill = fill(WHITE)
for i, (k, dia) in enumerate(DIES, 2):
    nom, bg, fg = SEC[k]
    c = v.cell(4, i, f"{dia.upper()}\n{nom}")
    c.font = Font(name=F, size=11, bold=True, color=fg); c.fill = fill(bg); c.alignment = center; c.border = box
v.row_dimensions[4].height = 44
for wk in range(1, 8):
    rr = 4 + wk
    wr = [x for x in rows if x["w"] == wk]
    d0, d1 = wr[0]["d"], wr[-1]["d"]
    c = v.cell(rr, 1, f"Setmana {wk}\n{d0.strftime('%d/%m')} a {d1.strftime('%d/%m')}")
    c.font = Font(name=F, size=10, bold=True, color=NAVY); c.fill = fill(PALE); c.alignment = center; c.border = box
    for i, x in enumerate(wr, 2):
        nom, bg, fg = SEC[x["k"]]
        txt = x["tec"] if x["k"] == "DT" else x["v"]
        c = v.cell(rr, i, txt)
        c.font = Font(name=F, size=10, color=fg, bold=(wk == 1)); c.fill = fill(bg); c.alignment = center; c.border = box
    v.row_dimensions[rr].height = 62

# ================= FULL 3: RESULTATS =================
s = wb.create_sheet("Resultats")
s.sheet_view.showGridLines = False
RH = ["Setmana", "Vídeos publicats", "Visualitzacions", "M'agrada", "Comentaris", "Compartits", "Desats", "Seguidors nous", "Interacció"]
RW = [14, 16, 16, 12, 13, 13, 10, 15, 12]
for i, wdt in enumerate(RW, 1):
    s.column_dimensions[L(i)].width = wdt
s.merge_cells("A1:I1")
c = s["A1"]; c.value = "@consegundas   Resultats setmana a setmana"
c.font = Font(name=F, size=20, bold=True, color=WHITE); c.fill = fill(NAVY); c.alignment = Alignment(vertical="center", indent=1)
s.row_dimensions[1].height = 44
s.merge_cells("A2:I2")
c = s["A2"]; c.value = "Es calcula sol a partir del full «Calendari». Cada diumenge el miro i apunto què canvio (RA3)."
c.font = Font(name=F, size=11, color=WHITE); c.fill = fill(DARK); c.alignment = Alignment(vertical="center", indent=1)
s.row_dimensions[2].height = 26
for i, h in enumerate(RH, 1):
    c = s.cell(4, i, h); c.font = Font(name=F, size=10, bold=True, color=WHITE); c.fill = fill(NAVY); c.alignment = center; c.border = box
s.row_dimensions[4].height = 30
CR = f"Calendari!$B${first}:$B${last}"
colmap = {3: "K", 4: "L", 5: "M", 6: "N", 7: "O", 8: "P"}
for wk in range(1, 8):
    rr = 4 + wk
    c = s.cell(rr, 1, f"Setmana {wk}")
    c.font = Font(name=F, size=10, bold=True, color=NAVY); c.fill = fill(PALE); c.alignment = center; c.border = box
    c = s.cell(rr, 2, f'=COUNTIFS({CR},{wk},Calendari!$J${first}:$J${last},"Publicat")')
    for ci, cl in colmap.items():
        s.cell(rr, ci, f"=SUMIF({CR},{wk},Calendari!${cl}${first}:${cl}${last})").number_format = "#,##0"
    s.cell(rr, 9, f'=IFERROR((D{rr}+E{rr}+F{rr}+G{rr})/C{rr},"")').number_format = "0.0%"
    for ci in range(2, 10):
        cc = s.cell(rr, ci); cc.font = Font(name=F, size=10, color=NAVY); cc.alignment = center; cc.border = box
        cc.fill = fill(ICE if wk % 2 == 0 else WHITE)
    s.row_dimensions[rr].height = 24
tr = 12
c = s.cell(tr, 1, "TOTAL"); c.font = Font(name=F, size=10, bold=True, color=WHITE); c.fill = fill(NAVY); c.alignment = center; c.border = box
for ci in range(2, 9):
    cc = s.cell(tr, ci, f"=SUM({L(ci)}5:{L(ci)}11)")
    cc.number_format = "#,##0"; cc.font = Font(name=F, size=10, bold=True, color=WHITE); cc.fill = fill(NAVY); cc.alignment = center; cc.border = box
cc = s.cell(tr, 9, f'=IFERROR((D{tr}+E{tr}+F{tr}+G{tr})/C{tr},"")')
cc.number_format = "0.0%"; cc.font = Font(name=F, size=10, bold=True, color=WHITE); cc.fill = fill(NAVY); cc.alignment = center; cc.border = box
s.row_dimensions[tr].height = 26

# Objectius
s.cell(14, 1, "Objectius").font = Font(name=F, size=13, bold=True, color=NAVY)
OH = ["Objectiu", "", "Meta", "Portem", "Progrés"]
for i, h in enumerate(OH, 1):
    if i == 2: continue
    c = s.cell(15, i if i != 1 else 1, h)
s.merge_cells("A15:B15")
for i, h in [(1, "Objectiu"), (3, "Meta"), (4, "Portem"), (5, "Progrés")]:
    c = s.cell(15, i, h); c.font = Font(name=F, size=10, bold=True, color=WHITE); c.fill = fill(BLUE); c.alignment = center; c.border = box
OBJ = [("Vídeos publicats", 35, "=B12"), ("Seguidors (TikTok + Instagram)", 500, "=H12")]
for j, (nom, meta, f) in enumerate(OBJ):
    rr = 16 + j
    s.merge_cells(start_row=rr, start_column=1, end_row=rr, end_column=2)
    c = s.cell(rr, 1, nom); c.font = Font(name=F, size=10, bold=True, color=NAVY); c.alignment = left; c.border = box; c.fill = fill(PALE)
    c = s.cell(rr, 3, meta); c.font = Font(name=F, size=10, color="0000FF"); c.alignment = center; c.border = box
    c = s.cell(rr, 4, f); c.font = Font(name=F, size=10, color=NAVY); c.alignment = center; c.border = box
    c = s.cell(rr, 5, f"=IFERROR(D{rr}/C{rr},0)"); c.number_format = "0%"; c.font = Font(name=F, size=10, bold=True, color=MID); c.alignment = center; c.border = box
    s.row_dimensions[rr].height = 24
c = s.cell(19, 1, "Metes: objectius SMART del projecte (els fixo jo; es revisen a la setmana 2). «Seguidors» suma la columna «Seguidors nous» del calendari.")
c.font = Font(name=F, size=9, italic=True, color=GREY)
s.conditional_formatting.add("E16:E17", CellIsRule(operator="greaterThanOrEqual", formula=["1"], fill=fill(NAVY), font=Font(name=F, bold=True, color=WHITE)))

for sh in wb.worksheets:
    sh.page_setup.orientation = "landscape"
    sh.page_setup.paperSize = sh.PAPERSIZE_A4
    sh.sheet_properties.pageSetUpPr.fitToPage = True
    sh.page_setup.fitToWidth = 1
    sh.page_setup.fitToHeight = 0
    sh.print_options.horizontalCentered = True
wb.save(OUT)
print("ok", first, last)
