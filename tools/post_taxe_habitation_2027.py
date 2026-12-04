#!/usr/bin/env python3
"""Carrousel « Actu » : taxe d'habitation sur les résidences secondaires, ce que la loi de finances 2026 change pour les gîtes et chambres d'hôtes à partir de 2027 (gîtes ruraux exonérés de plein droit, meublés classés et chambres d'hôtes sur délibération de la commune, partout en France)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from carrousel_lib import *

PROJ = work_dir("taxe-habitation-2027", "project")
N = 9
SRC_DGFIP = "Sources : DGFiP, Statistiques n° 52, via Toutsurmesfinances (25 nov. 2026) · CGI art. 1407 et 1407 ter"
SRC_LF = "Sources : loi n° 2026-103 du 19 fév. 2026 (loi de finances pour 2026), art. 55 · CGI art. 1407 et 1414 bis · P. Duvaux, avocat fiscaliste (12 avr. 2026)"
SRC_DEF = "Sources : Code du tourisme art. L. 324-6 · CGCT art. L. 5217-1 · Sénat, question écrite n° 09689 (30 juil. 2026)"
SRC_DELIB = "Sources : CGI art. 1414 bis et 1639 A bis · DGCL, modèle de délibération TH-6 (2026) · Que Choisir (28 mars 2026)"
SRC_FORM = "Sources : impots.gouv.fr, déclaration n° 1205-GD-SD (Cerfa 13567) · BOFiP BOI-IF-TH-10-40-20 · P. Duvaux (12 avr. 2026)"
slides = {}

slides["Main.dc.html"] = page("Couverture", category_pill("Actu", "actu"),
    f"""
    {title_boxes([("Taxe d'habitation :", "white", 66), ("exonération", "mint", 104), ("en vue pour 2027", "white", 68)])}
    <div>{para("Vous venez de recevoir l'avis de taxe d'habitation de votre gîte ? La loi de finances 2026 change la règle à partir de 2027 : gîtes ruraux exonérés d'office, meublés classés et chambres d'hôtes sur décision de la commune. Ce qui change, et ce qu'il faut faire.", 35, BODY, maxw=880)}
      <div style="width: 260px; height: 10px; border-radius: 5px; background: {ACCENT}; margin-top: 18px"></div></div>
    """,
    "L'actu des gîtes et chambres d'hôtes",
    f'<span style="display: inline-flex; align-items: center; gap: 10px; color: {INK}; font-weight: 900">Glisser {icon("arrow")}</span>',
    body_gap=44, cover=True)

slides["S1.dc.html"] = page("Pourquoi votre gîte paie", f"2 / {N}",
    f"""
    {title_plain(["Pourquoi votre gîte", "paie encore cette taxe"])}
    {para("La taxe d'habitation a disparu pour les résidences principales en 2023. Elle reste due pour tout logement meublé qui n'est pas une habitation principale : les résidences secondaires, et donc les meublés de tourisme.", 31)}
    {stat("1 094 €", "de taxe d'habitation en moyenne par résidence secondaire en 2025 (1 282 € pour un appartement, 1 051 € pour une maison)", 112)}
    {para("Dans les zones tendues, la commune peut y ajouter une majoration de 5 à 60 %. L'avis arrive en novembre, le paiement tombe en décembre.", 29, MUTED)}
    """,
    SRC_DGFIP, body_gap=30)

slides["S2.dc.html"] = page("Ce que change la loi", f"3 / {N}",
    f"""
    {title_plain(["Ce que change la loi", "de finances 2026"])}
    {para("Votée le 19 février 2026, elle contient deux nouveautés pour les hébergeurs, applicables à partir de l'imposition 2027.", 31)}
    <div style="display: flex; flex-direction: column; gap: 14px">
      {card("exonérés de plein droit, sans vote de la commune et sans demande (CGI art. 1407, II, 5°).", "Les gîtes ruraux :", light=True)}
      {card("toute commune ou intercommunalité peut désormais les exonérer par délibération (CGI art. 1414 bis). Jusqu'ici, seules les communes des zones France ruralités revitalisation (ex-ZRR) le pouvaient.", "Les meublés classés et les chambres d'hôtes :")}
    </div>
    """,
    SRC_LF, body_gap=30)

slides["S3.dc.html"] = page("Gîte rural : la définition", f"4 / {N}",
    f"""
    {title_plain(["« Gîte rural » :", "la nouvelle définition"])}
    {para("Le Code du tourisme (art. L. 324-6) réserve le nom aux meublés de tourisme qui remplissent trois conditions :", 31)}
    {numbered([
        ("Un signe de qualité officiel", "reconnu par l'État et défini par décret. Le classement en étoiles n'est pas exigé."),
        ("Une maison indépendante,", "ou un appartement dans un bâtiment de quatre logements au plus."),
        ("Hors d'une métropole", "au sens du Code général des collectivités territoriales (art. L. 5217-1)."),
    ])}
    {para("Point d'attention : le décret qui liste les signes de qualité n'était pas paru mi-septembre 2026, et une question écrite au Sénat (30 juillet) attendait encore sa réponse. Sans lui, personne ne sait quels labels comptent.", 27, MUTED)}
    """,
    SRC_DEF, body_gap=28)

slides["S4.dc.html"] = page("La commune décide", f"5 / {N}",
    f"""
    {title_plain(["Classés et chambres d'hôtes :", "la commune décide"], 66)}
    {para("Pour un meublé classé ou une chambre d'hôtes, rien n'est automatique. Il faut une délibération de la commune ou de l'intercommunalité, prise avant le 1er octobre pour s'appliquer l'année suivante.", 31)}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {item("Pour 2027, le vote devait avoir lieu avant le 1er octobre 2026 : c'est fait, ou ce n'est pas fait", "no")}
      {item("La délibération reste valable tant qu'elle n'est pas rapportée : pas besoin de la revoter chaque année", "yes")}
      {item("La commune choisit : les meublés classés, les chambres d'hôtes, ou les deux. Les meublés non classés ne sont jamais concernés", "no")}
    </div>
    """,
    SRC_DELIB, body_gap=30)

slides["S5.dc.html"] = page("Ce qui est exonéré", f"6 / {N}",
    f"""
    {title_plain(["Ce qui est exonéré,", "et ce qui ne l'est pas"])}
    {para("L'exonération ne porte que sur la surface affectée à l'activité touristique, pas sur toute la propriété.", 31)}
    <div style="display: flex; flex-direction: column; gap: 14px">
      {card("exonérée pour l'ensemble du logement loué, s'il est classé au 1er janvier de l'année d'imposition.", "La maison louée en gîte :", light=True)}
      {card("exonérée pour les chambres, pas pour les pièces que vous partagez avec vos hôtes (salon, cuisine, couloirs).", "La chambre d'hôtes chez vous :")}
      {card("aucune exonération possible, dans aucune commune.", "Le meublé non classé :")}
    </div>
    """,
    SRC_DELIB, body_gap=30)

slides["S6.dc.html"] = page("Ce que vous devez faire", f"7 / {N}",
    f"""
    {title_plain(["Ce que vous devez faire", "avant le 1er mars 2027"])}
    {numbered([
        ("Demandez à votre mairie", "ou à votre intercommunalité si l'exonération de l'article 1414 bis a été votée avant le 1er octobre 2026, et pour quelle catégorie."),
        ("Si oui, déposez la déclaration n° 1205-GD-SD", "(Cerfa 13567) à votre centre des finances publiques avant le 1er mars 2027, avec la décision de classement ou la déclaration de chambre d'hôtes. À refaire chaque année."),
        ("Si non, écrivez au maire :", "une délibération prise avant le 1er octobre 2027 vous exonère pour 2028. Les voisins hébergeurs peuvent signer avec vous."),
        ("Gîte rural :", "rien à demander, mais attendez le décret pour savoir si votre label compte."),
    ])}
    """,
    SRC_FORM, body_gap=28)

slides["S7.dc.html"] = page("Le calendrier", f"8 / {N}",
    f"""
    {title_plain(["Le calendrier", "à retenir"])}
    {numbered([
        ("Décembre 2026 :", "vous payez la taxe d'habitation 2026, inchangée. La loi ne s'applique pas à l'avis que vous avez reçu."),
        ("1er janvier 2027 :", "le classement doit être en cours de validité pour l'exonération 2027."),
        ("1er mars 2027 :", "date limite de la déclaration 1205-GD-SD si votre commune a délibéré."),
        ("1er octobre 2027 :", "date limite pour qu'une commune vote l'exonération applicable en 2028."),
        ("Automne 2027 :", "premier avis de taxe d'habitation avec, pour les gîtes ruraux, l'exonération automatique."),
    ])}
    """,
    SRC_DELIB, body_gap=32)

slides["S8.dc.html"] = page("À retenir", f"9 / {N}",
    f"""
    {title_plain(["À retenir"])}
    {numbered([
        ("Gîtes ruraux :", "exonérés de taxe d'habitation de plein droit à partir de 2027, dès que le décret sur les labels sera paru."),
        ("Meublés classés et chambres d'hôtes :", "exonération possible partout en France, mais seulement si votre commune l'a votée avant le 1er octobre."),
        ("Vous :", "une déclaration 1205-GD-SD avant le 1er mars de chaque année, et un courrier au maire si rien n'a été voté."),
    ])}
    {para("Sources : loi n° 2026-103 du 19 fév. 2026 (loi de finances pour 2026), art. 55 · CGI art. 1407, 1414 bis, 1639 A bis · Code du tourisme art. L. 324-6 · DGCL, modèle TH-6 2026 · DGFiP, Statistiques n° 52 (via Toutsurmesfinances, 25 nov. 2026) · Que Choisir, 28 mars 2026 · P. Duvaux, avocat fiscaliste, 12 avr. 2026 · Sénat, QE n° 09689. Le décret d'application sur les gîtes ruraux n'était pas paru à notre connaissance au 4 déc. 2026.", 21, MUTED)}
    """,
    "Chaque semaine, ce qui change pour les gîtes et chambres d'hôtes",
    f'<span style="display: inline-flex; align-items: center; gap: 10px; color: {VIOLET}; font-weight: 900">Suivez-nous {icon("arrow")}</span>',
    body_gap=28)

order = list(slides.keys())
titles = ["1 · Couverture", "2 · Pourquoi votre gîte paie", "3 · Ce que change la loi", "4 · Gîte rural : définition", "5 · La commune décide", "6 · Ce qui est exonéré", "7 · Ce que vous devez faire", "8 · Calendrier", "9 · À retenir"]
write_all(slides, PROJ)
json.dump(canvas_json("Carrousel taxe d'habitation 2027", order, titles), open(PROJ + "/canvas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
render_all(PROJ, order, work_dir("taxe-habitation-2027", "png"))
print("ok", len(order))
