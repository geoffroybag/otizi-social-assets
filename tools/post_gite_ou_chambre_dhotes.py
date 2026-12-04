#!/usr/bin/env python3
"""Carrousel « Vie d'hôte » : gîte ou chambre d'hôtes, deux métiers (définitions du Code du tourisme, accueil, table d'hôtes, démarches, cotisations, classement, quotidien)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from carrousel_lib import *

PROJ = work_dir("gite-ou-chambre-dhotes", "project")
N = 9
SRC_SP = "Sources : service-public.gouv.fr, fiches F17452 (chambres d'hôtes) et F2043 (meublés de tourisme), vérifiées le 21 mai 2026"
SRC_CT = "Sources : Code du tourisme art. L. 324-1-1, L. 324-3, D. 324-13 · service-public.gouv.fr, F17452 et F2043"
SRC_CH = "Source : service-public.gouv.fr, fiche F17452 « Ouvrir une chambre d'hôtes » (vérifiée le 21 mai 2026)"
SRC_COT = "Sources : Compta Online, taux micro-social 2026 (d'après l'Urssaf) · service-public.gouv.fr, F17452 (affiliation à 13 % du PASS)"
SRC_TS = "Sources : service-public.gouv.fr, F17452 et F2043 · DGCL, barème 2027 de la taxe de séjour (collectivites-locales.gouv.fr)"
NOSRC = "Vie d'hôte · gîtes et chambres d'hôtes"
slides = {}

slides["Main.dc.html"] = page("Couverture", category_pill("Vie d'hôte", "vie"),
    f"""
    {title_boxes([("Gîte ou", "white", 104), ("chambre d'hôtes :", "mint", 76), ("deux métiers", "white", 92)])}
    <div>{para("Même maison, même région, parfois les mêmes voyageurs. Mais la loi, les démarches, les charges et le quotidien n'ont rien à voir. Ce qui sépare vraiment les deux, point par point.", 36, BODY, maxw=860)}
      <div style="width: 260px; height: 10px; border-radius: 5px; background: {ACCENT}; margin-top: 18px"></div></div>
    """,
    "La vie des gîtes et chambres d'hôtes",
    f'<span style="display: inline-flex; align-items: center; gap: 10px; color: {INK}; font-weight: 900">Glisser {icon("arrow")}</span>',
    body_gap=44, cover=True)

slides["S1.dc.html"] = page("Deux définitions", f"2 / {N}",
    f"""
    {title_plain(["Deux définitions dans", "le Code du tourisme"])}
    <div style="display: flex; flex-direction: column; gap: 14px">
      {card("une maison ou un appartement loué en entier, à l'usage exclusif du client, pour une courte durée : 90 jours consécutifs au plus pour un même client.", "Le gîte est un meublé de tourisme :", light=True)}
      {card("une chambre meublée chez l'habitant, louée à la nuitée avec des prestations. Cinq chambres et quinze clients au maximum ; au-delà, l'appellation est interdite.", "La chambre d'hôtes :")}
    </div>
    {para("Le gîte vend un logement. La chambre d'hôtes vend une nuit chez quelqu'un. Tout le reste découle de là.", 29, MUTED)}
    """,
    SRC_CT, body_gap=30)

slides["S2.dc.html"] = page("L'accueil", f"3 / {N}",
    f"""
    {title_plain(["L'accueil : en personne,", "ou en autonomie"], 70)}
    {para("En chambre d'hôtes, l'accueil est assuré par l'habitant, en personne. La boîte à clés est interdite. Le petit-déjeuner est servi par le loueur lui-même, le linge fourni et le ménage fait avant chaque séjour.", 31)}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {item("Chambre d'hôtes : vous êtes là à l'arrivée, et chaque matin pour le petit-déjeuner", "yes")}
      {item("Gîte : l'arrivée autonome est possible, le client est chez lui, vous passez entre deux séjours", "yes")}
      {item("Chambre d'hôtes sans hôte sur place : ce n'est plus une chambre d'hôtes", "no")}
    </div>
    """,
    SRC_CH, body_gap=30)

slides["S3.dc.html"] = page("La table d'hôtes", f"4 / {N}",
    f"""
    {title_plain(["La table d'hôtes :", "pas pour le gîte"])}
    {para("Le repas du soir est facultatif en chambre d'hôtes, et strictement encadré : un menu unique, une seule table, servi aux seuls occupants des chambres, prix affiché boissons comprises.", 31)}
    <div style="display: flex; flex-direction: column; gap: 14px">
      {card("servir du vin impose une formation de sept heures (permis d'exploitation « loueur de chambres d'hôtes », valable dix ans) et une licence.", "L'alcool :", light=True)}
      {card("un propriétaire de gîte qui sert des repas à ses locataires devient un restaurant, avec les règles qui vont avec.", "Le gîte :")}
    </div>
    """,
    SRC_CH, body_gap=30)

slides["S4.dc.html"] = page("Les démarches", f"5 / {N}",
    f"""
    {title_plain(["Les démarches", "avant d'ouvrir"])}
    <div style="display: flex; flex-direction: column; gap: 14px">
      {card("déclaration en mairie (Cerfa 13566, 450 € d'amende sinon) et immatriculation obligatoire comme activité commerciale, quel que soit le revenu : louer sans numéro Siren est du travail dissimulé.", "Chambre d'hôtes :", light=True)}
      {card("déclaration en mairie (Cerfa 14004) ou, dans les communes qui l'ont instauré, numéro d'enregistrement à afficher sur chaque annonce ; inscription gratuite au répertoire Sirene pour obtenir un Siret.", "Gîte :")}
    </div>
    {para("Dans les grandes villes, le gîte peut en plus nécessiter une autorisation de changement d'usage. La chambre d'hôtes, elle, reste un local d'habitation.", 29, MUTED)}
    """,
    SRC_SP, body_gap=28)

slides["S5.dc.html"] = page("Les cotisations", f"6 / {N}",
    f"""
    {title_plain(["Les cotisations :", "6 % contre 21,2 %"])}
    <div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px">
      <div style="background: #FFFFFF; border: 2px solid {LINE}; border-radius: 18px; padding: 28px; display: flex; flex-direction: column; gap: 10px">
        <div style="font-size: 104px; line-height: 0.9; font-weight: 900; letter-spacing: -0.04em; color: {VIOLET}">6 %</div>
        <div style="font-size: 27px; line-height: 1.3; color: {BODY}">du chiffre d'affaires en micro-social pour un gîte classé en meublé de tourisme.</div>
      </div>
      <div style="background: {VIOLET}; color: #FFFFFF; border-radius: 18px; padding: 28px; display: flex; flex-direction: column; gap: 10px">
        <div style="font-size: 104px; line-height: 0.9; font-weight: 900; letter-spacing: -0.04em; color: {ACCENT}">21,2 %</div>
        <div style="font-size: 27px; line-height: 1.3">pour une chambre d'hôtes en micro-entreprise depuis le 1er janvier 2026.</div>
      </div>
    </div>
    {para("La chambre d'hôtes s'affilie dès que son revenu imposable dépasse 13 % du plafond de la Sécurité sociale, soit 6 248 € en 2026. Un gîte non classé en micro-entreprise paie aussi 21,2 %.", 29, MUTED)}
    """,
    SRC_COT, body_gap=30)

slides["S6.dc.html"] = page("Étoiles et taxe de séjour", f"7 / {N}",
    f"""
    {title_plain(["Des étoiles pour l'un,", "pas pour l'autre"])}
    {para("Le gîte peut se faire classer de une à cinq étoiles : démarche facultative, payante, valable cinq ans. La chambre d'hôtes n'a pas de classement officiel, seulement des labels privés.", 31)}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {item("Taxe de séjour 2027 : la chambre d'hôtes a sa propre case, de 0,20 à 0,80 € par nuit et par personne", "yes")}
      {item("Le gîte classé est taxé selon ses étoiles ; le non classé, de 1 à 5 % du prix de la nuit", "yes")}
      {item("Les étoiles ouvrent aussi l'abattement fiscal majoré et, en 2027, l'exonération possible de taxe d'habitation", "yes")}
    </div>
    """,
    SRC_TS, body_gap=28)

slides["S7.dc.html"] = page("Le quotidien", f"8 / {N}",
    f"""
    {title_plain(["Deux quotidiens,", "deux tempéraments"])}
    <div style="display: flex; flex-direction: column; gap: 14px">
      {card("des inconnus dans votre cuisine chaque matin, la conversation au petit-déjeuner, le conseil de balade. On vend sa présence, et on ne part pas en week-end.", "La chambre d'hôtes, c'est :", light=True)}
      {card("le ménage entre deux séjours, la boîte à clés, le message à distance. On vend un lieu, et on garde ses soirées.", "Le gîte, c'est :")}
    </div>
    {para("Beaucoup d'hôtes font les deux. Mais rares sont ceux qui aiment les deux de la même façon : la question à se poser n'est pas « lequel rapporte », mais « lequel me ressemble ».", 29, MUTED)}
    """,
    NOSRC, body_gap=30)

slides["S8.dc.html"] = page("À retenir", f"9 / {N}",
    f"""
    {title_plain(["À retenir"])}
    {numbered([
        ("Le gîte", "vend un logement entier, en autonomie possible, classable en étoiles, 90 jours consécutifs au plus par client."),
        ("La chambre d'hôtes", "vend une nuit chez l'habitant : accueil en personne, petit-déjeuner, cinq chambres et quinze clients au plus, pas d'étoiles."),
        ("Les charges", "ne sont pas les mêmes : 6 % de cotisations pour un gîte classé en micro-social, 21,2 % pour une chambre d'hôtes."),
    ])}
    {para("Sources : service-public.gouv.fr, fiches F17452 « Ouvrir une chambre d'hôtes » et F2043 « Meublé de tourisme » (vérifiées le 21 mai 2026) · Code du tourisme art. L. 324-1-1, L. 324-3, D. 324-13 · Compta Online, taux micro-social 2026 · DGCL, barème 2027 de la taxe de séjour.", 21, MUTED)}
    """,
    "Chaque semaine, ce qui change pour les gîtes et chambres d'hôtes",
    f'<span style="display: inline-flex; align-items: center; gap: 10px; color: {VIOLET}; font-weight: 900">Suivez-nous {icon("arrow")}</span>',
    body_gap=28)

order = list(slides.keys())
titles = ["1 · Couverture", "2 · Deux définitions", "3 · L'accueil", "4 · La table d'hôtes", "5 · Les démarches", "6 · Les cotisations", "7 · Étoiles et taxe de séjour", "8 · Le quotidien", "9 · À retenir"]
write_all(slides, PROJ)
json.dump(canvas_json("Carrousel gîte ou chambre d'hôtes", order, titles), open(PROJ + "/canvas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
render_all(PROJ, order, work_dir("gite-ou-chambre-dhotes", "png"))
print("ok", len(order))
