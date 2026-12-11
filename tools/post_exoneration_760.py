#!/usr/bin/env python3
"""Carrousel « Actu » : chambres d'hôtes, l'exonération d'impôt des recettes jusqu'à 760 € par an (CGI art. 35 bis, II) s'arrête pour les locations réalisées après le 31 décembre 2026 ; état du budget 2027 au 11 décembre 2026 (version « ce qui est prévu »)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from carrousel_lib import *

PROJ = work_dir("exoneration-760", "project")
N = 9
SRC_BOFIP = "Sources : CGI art. 35 bis, II · BOFiP, BOI-BIC-CHAMP-40-20 (version du 19 août 2026)"
SRC_DATE = "Sources : loi n° 2023-1322 du 29 déc. 2023 (loi de finances pour 2024), art. 38 · BOFiP, BOI-BIC-CHAMP-40-20 (19 août 2026)"
SRC_SENAT = "Sources : Sénat, amendements n° I-1187 et I-580 rect. octies et dossier législatif du PLF 2027 (11 déc. 2026) · Public Sénat (9 déc. 2026)"
SRC_MICRO = "Sources : BOFiP, actualité du 19 août 2026 (micro-BIC : 83 600 €, abattement de 50 %) · CGI art. 50-0 · Sénat, amendement n° I-2063 · Public Sénat (25 nov. 2026)"
SRC_OBLIG = "Sources : service-public.gouv.fr, fiche F17452 (chambres d'hôtes) · Compta Online (seuil d'affiliation 2026)"
SRC_CAL = "Sources : BOFiP, BOI-BIC-CHAMP-40-20 (19 août 2026) · Legifiscal (10 déc. 2026) pour le calendrier du budget"
slides = {}

slides["Main.dc.html"] = page("Couverture", category_pill("Actu", "actu"),
    f"""
    {title_boxes([("Chambres d'hôtes :", "white", 70), ("les 760 €", "mint", 118), ("s'arrêtent le 31 déc.", "white", 64)])}
    <div>{para("Jusqu'à 760 € de recettes par an, louer une chambre chez soi à des voyageurs échappe à l'impôt sur le revenu. La règle expire le 31 décembre 2026 et, à ce jour, le budget 2027 ne la prolonge pas. Ce qui est prévu au 1er janvier.", 35, BODY, maxw=880)}
      <div style="width: 260px; height: 10px; border-radius: 5px; background: {ACCENT}; margin-top: 18px"></div></div>
    """,
    "L'actu des gîtes et chambres d'hôtes",
    f'<span style="display: inline-flex; align-items: center; gap: 10px; color: {INK}; font-weight: 900">Glisser {icon("arrow")}</span>',
    body_gap=44, cover=True)

slides["S1.dc.html"] = page("La règle des 760 €", f"2 / {N}",
    f"""
    {title_plain(["La règle", "des 760 €"])}
    {para("Le Code général des impôts exonère d'impôt sur le revenu les personnes qui mettent « de façon habituelle à la disposition du public » une ou plusieurs pièces de leur habitation principale, tant que les recettes restent sous un plafond.", 31)}
    {stat("760&nbsp;€", "de recettes par an, toutes taxes comprises, petit-déjeuner et autres prestations inclus", 140)}
    {para("C'est le régime des toutes petites activités de chambres d'hôtes : quelques nuits par an, chez soi, à des voyageurs de passage.", 29, MUTED)}
    """,
    SRC_BOFIP, body_gap=32)

slides["S2.dc.html"] = page("Un plafond vite atteint", f"3 / {N}",
    f"""
    {title_plain(["Un plafond", "vite atteint"])}
    {para("Le plafond s'apprécie sur le total des recettes de l'année, pas chambre par chambre : l'administration parle de « recettes brutes annuelles ».", 31)}
    <div style="display: flex; flex-direction: column; gap: 14px">
      {card("à 76 € la nuit petit-déjeuner compris, le plafond est atteint à la dixième nuit de l'année.", "Un exemple :", light=True)}
      {card("au-delà de 760 €, c'est la totalité des recettes qui devient imposable, pas seulement ce qui dépasse.", "Pas de demi-mesure :")}
      {card("la plupart des chambres d'hôtes ouvertes à la saison sont déjà au-dessus, et déjà imposées. Pour elles, le 31 décembre ne change rien.", "Qui est concerné ?")}
    </div>
    """,
    SRC_BOFIP, body_gap=30)

slides["S3.dc.html"] = page("La date", f"4 / {N}",
    f"""
    {title_plain(["Pourquoi", "le 31 décembre 2026"])}
    {para("L'exonération n'a jamais été permanente : elle est votée pour quelques années, puis prolongée. La dernière prolongation date de la loi de finances pour 2024.", 31)}
    {card("l'exonération « s'applique aux locations ou sous-locations réalisées jusqu'au 31 décembre 2026 ».", "Ce qu'écrit l'administration fiscale :", light=True)}
    {para("Sans nouveau vote, les nuits louées à partir du 1er janvier 2027 n'en bénéficient plus. La même date vaut pour l'autre exonération de l'article 35 bis : la chambre louée à un locataire qui y habite (étudiant, salarié saisonnier).", 30)}
    """,
    SRC_DATE, body_gap=32)

slides["S4.dc.html"] = page("Le budget 2027", f"5 / {N}",
    f"""
    {title_plain(["Où en est", "le budget 2027"])}
    {numbered([
        ("Au Sénat, fin novembre :", "deux amendements identiques prolongent jusqu'au 31 décembre 2029 l'exonération de la chambre louée à un locataire. Ils ne visent que le I de l'article 35 bis."),
        ("Les 760 € des chambres d'hôtes", "sont au II du même article. Les amendements adoptés que nous avons lus n'y touchent pas."),
        ("Le 9 décembre :", "le Sénat adopte le budget par 188 voix contre 123. Le soir même, députés et sénateurs échouent à s'accorder en commission mixte paritaire."),
        ("Depuis :", "le texte est reparti en nouvelle lecture à l'Assemblée nationale. Rien n'est définitif."),
    ])}
    """,
    SRC_SENAT, body_gap=28)

slides["S5.dc.html"] = page("Au 1er janvier 2027", f"6 / {N}",
    f"""
    {title_plain(["Au 1er janvier 2027,", "si rien ne change"], 72)}
    {para("Les recettes de chambres d'hôtes deviennent imposables dès le premier euro, dans la catégorie des bénéfices industriels et commerciaux.", 31)}
    {stat("50&nbsp;%", "d'abattement en micro-BIC : l'impôt porte sur la moitié des recettes (abattement minimum de 305 €)", 140)}
    {card("700 € de recettes en 2027, c'est 350 € ajoutés à votre revenu imposable, à déclarer au printemps 2028.", "Un exemple :")}
    {para("Le Sénat a aussi voté, le 24 novembre, le retour à un abattement de 71 % pour les chambres d'hôtes. Là encore, rien n'est définitif.", 28, MUTED)}
    """,
    SRC_MICRO, body_gap=28)

slides["S6.dc.html"] = page("Ce qui ne change pas", f"7 / {N}",
    f"""
    {title_plain(["Ce qui ne dépend", "pas des 760 €"])}
    {para("L'exonération ne concerne que l'impôt sur le revenu. Le reste s'applique déjà, quel que soit le montant de vos recettes.", 31)}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {item("La déclaration en mairie (Cerfa 13566) avant d'accueillir vos premiers hôtes", "yes")}
      {item("L'immatriculation de l'activité, obligatoire pour toute chambre d'hôtes", "yes")}
      {item("La taxe de séjour, si votre commune l'a instaurée", "yes")}
      {item("Les cotisations sociales : affiliation obligatoire au-delà d'un revenu de 6 248 € en 2026", "yes")}
    </div>
    """,
    SRC_OBLIG, body_gap=30)

slides["S7.dc.html"] = page("Que faire", f"8 / {N}",
    f"""
    {title_plain(["Que faire", "avant le 31 décembre"])}
    {numbered([
        ("Faites le total de vos recettes 2026,", "petit-déjeuner compris. Sous 760 €, elles sont exonérées d'impôt sur le revenu. Au-dessus, elles sont imposables en totalité."),
        ("Gardez un relevé daté de chaque nuit :", "l'administration retient les locations « réalisées » jusqu'au 31 décembre. Pour un séjour à cheval sur le Nouvel An, posez la question à votre service des impôts."),
        ("Prévoyez 2027 sans l'exonération :", "chaque recette comptera, même pour deux week-ends par an."),
        ("Suivez le vote final du budget :", "le gouvernement vise une adoption définitive avant Noël. Un amendement de dernière minute reste possible."),
    ])}
    """,
    SRC_CAL, body_gap=28)

slides["S8.dc.html"] = page("À retenir", f"9 / {N}",
    f"""
    {title_plain(["À retenir"])}
    {numbered([
        ("La règle :", "jusqu'à 760 € de recettes par an, les chambres d'hôtes chez l'habitant ne paient pas d'impôt sur le revenu. Elle vaut pour les nuits louées jusqu'au 31 décembre 2026."),
        ("Le budget 2027 :", "le Sénat a prolongé l'exonération voisine (chambre louée à un locataire) jusqu'en 2029, pas celle des 760 €, d'après les amendements que nous avons lus."),
        ("Au 1er janvier, sans nouveau vote :", "imposition dès le premier euro, avec 50 % d'abattement en micro-BIC."),
    ])}
    {para("Sources : CGI art. 35 bis et 50-0 · BOFiP, BOI-BIC-CHAMP-40-20 et actualité du 19 août 2026 · loi n° 2023-1322 du 29 déc. 2023, art. 38 · Sénat, amendements n° I-1187, I-580 rect. octies et I-2063, dossier législatif du PLF 2027 · Public Sénat (25 nov. et 9 déc. 2026) · Legifiscal (10 déc. 2026) · service-public.gouv.fr, F17452. État au 11 décembre 2026 : le budget 2027 n'est pas définitivement adopté.", 21, MUTED)}
    """,
    "Chaque semaine, ce qui change pour les gîtes et chambres d'hôtes",
    f'<span style="display: inline-flex; align-items: center; gap: 10px; color: {VIOLET}; font-weight: 900">Suivez-nous {icon("arrow")}</span>',
    body_gap=28)

order = list(slides.keys())
titles = ["1 · Couverture", "2 · La règle des 760 €", "3 · Un plafond vite atteint", "4 · Pourquoi le 31 décembre", "5 · Le budget 2027", "6 · Au 1er janvier 2027", "7 · Ce qui ne change pas", "8 · Que faire", "9 · À retenir"]
write_all(slides, PROJ)
json.dump(canvas_json("Carrousel exonération 760 € chambres d'hôtes", order, titles), open(PROJ + "/canvas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
render_all(PROJ, order, work_dir("exoneration-760", "png"))
print("ok", len(order))
