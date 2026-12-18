#!/usr/bin/env python3
"""Carrousel « Actu » : la loi Le Meur (loi n° 2024-1039 du 19 novembre 2024) deux ans après : ce qui s'applique (fiscalité, pouvoirs des communes, copropriété), ce qui attend (enregistrement national, DPE pour tous en 2034), les sanctions. État au 18 décembre 2026, sans chiffre de bilan national (aucun trouvé)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from carrousel_lib import *

PROJ = work_dir("loi-le-meur-deux-ans", "project")
N = 9
SRC_SP24 = "Source : service-public.gouv.fr, « Locations touristiques : de nouvelles règles en 2025 ? » (mise à jour le 20 janv. 2025)"
SRC_FISC = "Sources : service-public.gouv.fr, actualités du 20 janv. 2025 et du 27 juil. 2026"
SRC_COM = "Sources : service-public.gouv.fr (20 janv. 2025) · Localtis, Banque des Territoires (23 avr. 2025)"
SRC_COPRO = "Sources : service-public.gouv.fr (20 janv. 2025 et 27 juil. 2026) · Localtis, Banque des Territoires (20 mars 2026)"
SRC_ENR = "Sources : DGE, « L'API meublés » et foire aux questions (26 nov. 2026) · Localtis, Banque des Territoires (20 mars 2026)"
slides = {}

slides["Main.dc.html"] = page("Couverture", category_pill("Actu", "actu"),
    f"""
    {title_boxes([("Loi Le Meur :", "white", 92), ("deux ans après,", "mint", 86), ("où en est-on ?", "white", 90)])}
    <div>{para("Votée le 19 novembre 2024, la loi sur les meublés de tourisme devait tout changer : impôts, pouvoirs des maires, copropriétés, diagnostic énergétique, numéro d'enregistrement. Ce qui s'applique déjà, et ce qui attend encore.", 35, BODY, maxw=880)}
      <div style="width: 260px; height: 10px; border-radius: 5px; background: {ACCENT}; margin-top: 18px"></div></div>
    """,
    "L'actu des gîtes et chambres d'hôtes",
    f'<span style="display: inline-flex; align-items: center; gap: 10px; color: {INK}; font-weight: 900">Glisser {icon("arrow")}</span>',
    body_gap=44, cover=True)

slides["S1.dc.html"] = page("Une loi, cinq chantiers", f"2 / {N}",
    f"""
    {title_plain(["Une loi,", "cinq chantiers"])}
    {para("La loi du 19 novembre 2024, dite loi Le Meur, encadre les meublés de tourisme. Deux ans plus tard, tout n'avance pas à la même vitesse.", 31)}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {item("La fiscalité : en vigueur", "yes")}
      {item("Les pouvoirs des communes : en vigueur", "yes")}
      {item("La copropriété : en vigueur", "yes")}
      {item("Le diagnostic énergétique : par étapes, jusqu'en 2034", "yes")}
      {item("Le numéro d'enregistrement national : en retard", "no")}
    </div>
    """,
    SRC_SP24, body_gap=28)

slides["S2.dc.html"] = page("La fiscalité", f"3 / {N}",
    f"""
    {title_plain(["Fiscalité :", "c'est appliqué"])}
    {para("Depuis les revenus de 2025, le régime micro-BIC est moins généreux pour la location touristique.", 31)}
    {stat("30&nbsp;%", "d'abattement pour un meublé non classé, jusqu'à 15 000 € de recettes par an", 120)}
    {stat("50&nbsp;%", "pour un meublé classé ou des chambres d'hôtes, jusqu'à 83 600 € pour les revenus de 2026", 120)}
    {para("Avant la loi : 50 % pour un meublé non classé, 71 % pour un meublé classé ou des chambres d'hôtes. Au-delà des plafonds, c'est le régime réel.", 28, MUTED)}
    """,
    SRC_FISC, body_gap=30)

slides["S3.dc.html"] = page("Les communes", f"4 / {N}",
    f"""
    {title_plain(["Communes :", "des outils en plus"])}
    {para("La loi ne fixe pas de règle nationale : elle donne des leviers aux maires. Tout dépend donc de votre commune.", 31)}
    {numbered([
        ("90 jours au lieu de 120", "par an pour louer sa résidence principale, si le conseil municipal le décide. Paris et Avignon l'ont fait dès 2025."),
        ("Des quotas", "d'autorisations de meublés de tourisme."),
        ("Des secteurs réservés", "aux résidences principales dans le plan local d'urbanisme, pour les constructions nouvelles."),
    ])}
    {para("Nous n'avons trouvé aucun décompte national des communes qui ont utilisé ces outils.", 27, MUTED)}
    """,
    SRC_COM, body_gap=26)

slides["S4.dc.html"] = page("La copropriété", f"5 / {N}",
    f"""
    {title_plain(["Copropriété :", "les deux tiers suffisent"], 70)}
    {para("Interdire les meublés de tourisme dans un immeuble demandait l'unanimité. La loi a abaissé la barre.", 31)}
    <div style="display: flex; flex-direction: column; gap: 14px">
      {card("un vote aux deux tiers des voix peut interdire la location touristique. Le Conseil constitutionnel a validé la mesure : elle vise les résidences secondaires, dans les immeubles dont le règlement réserve déjà les lots à l'habitation.", "La règle :", light=True)}
      {card("un copropriétaire qui se déclare en mairie comme loueur doit en informer son syndic.", "L'obligation :")}
      {card("les nouveaux règlements doivent dire si la location touristique est autorisée ou interdite.", "Pour la suite :")}
    </div>
    """,
    SRC_COPRO, body_gap=28)

slides["S5.dc.html"] = page("Le DPE", f"6 / {N}",
    f"""
    {title_plain(["DPE : l'échéance", "qui compte, c'est 2034"], 70)}
    {para("Aujourd'hui, le diagnostic de performance énergétique n'est exigé que des nouveaux meublés soumis à une autorisation de changement d'usage.", 30)}
    {stat("2034", "au 1er janvier, seuls les logements classés de A à D pourront être loués en meublé de tourisme", 130)}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {item("À cette date, le maire pourra demander votre DPE", "yes")}
      {item("Sans réponse : une astreinte de 100 € par jour", "no")}
    </div>
    {para("Un DPE est valable dix ans : celui que vous feriez aujourd'hui servira encore en 2034.", 27, MUTED)}
    """,
    SRC_SP24, body_gap=26)

slides["S6.dc.html"] = page("L'enregistrement national", f"7 / {N}",
    f"""
    {title_plain(["Le numéro national :", "en retard"], 72)}
    {para("La loi promettait un téléservice unique au plus tard le 20 mai 2026 : un numéro pour chaque meublé, dans toutes les communes.", 31)}
    {stat("T1&nbsp;2027", "la mise en service est maintenant « prévue pour le premier trimestre de l'année 2027 », écrit l'administration", 100)}
    <div style="display: flex; flex-direction: column; gap: 14px">
      {card("depuis les décrets du 20 mars 2026, les communes peuvent consulter les données que les plateformes transmettent sur chaque meublé loué.", "Ce qui fonctionne déjà :")}
    </div>
    {para("D'ici l'ouverture, les règles de votre commune s'appliquent. Les chambres d'hôtes ne sont pas concernées.", 28, MUTED)}
    """,
    SRC_ENR, body_gap=28)

slides["S7.dc.html"] = page("Les sanctions", f"8 / {N}",
    f"""
    {title_plain(["Les sanctions", "ont grimpé"])}
    {para("La loi a relevé les plafonds. Ce sont des maximums, pas des tarifs.", 31)}
    {numbered([
        ("20 000 €", "pour une fausse déclaration ou un faux numéro d'enregistrement."),
        ("15 000 €", "d'amende civile pour une résidence principale louée au-delà du plafond de jours."),
        ("10 000 €", "pour un meublé loué sans enregistrement."),
        ("5 000 €", "pour une location qui ne respecte pas les règles du DPE."),
    ])}
    """,
    SRC_SP24, body_gap=28)

slides["S8.dc.html"] = page("À retenir", f"9 / {N}",
    f"""
    {title_plain(["À retenir"])}
    {numbered([
        ("Déjà là :", "le micro-BIC à 30 % ou 50 %, les pouvoirs des maires, le vote aux deux tiers en copropriété."),
        ("En attente :", "le numéro d'enregistrement national, annoncé pour le premier trimestre 2027."),
        ("À préparer :", "le DPE. En 2034, il faudra être classé de A à D pour louer."),
        ("À faire :", "demander à votre mairie ce qu'elle a voté. La loi s'applique commune par commune."),
    ])}
    {para("Sources : loi n° 2024-1039 du 19 nov. 2024 · service-public.gouv.fr, actualités mises à jour le 20 janv. 2025 et publiées le 27 juil. 2026 · Direction générale des entreprises, « L'API meublés » (26 nov. 2026) · Localtis, Banque des Territoires (23 avr. 2025 et 20 mars 2026). État au 18 décembre 2026, hors budget 2027.", 21, MUTED)}
    """,
    "Chaque semaine, ce qui change pour les gîtes et chambres d'hôtes",
    f'<span style="display: inline-flex; align-items: center; gap: 10px; color: {VIOLET}; font-weight: 900">Suivez-nous {icon("arrow")}</span>',
    body_gap=26)

order = list(slides.keys())
titles = ["1 · Couverture", "2 · Cinq chantiers", "3 · Fiscalité", "4 · Communes", "5 · Copropriété", "6 · DPE", "7 · Numéro national", "8 · Sanctions", "9 · À retenir"]
write_all(slides, PROJ)
json.dump(canvas_json("Carrousel loi Le Meur, deux ans après", order, titles), open(PROJ + "/canvas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
render_all(PROJ, order, work_dir("loi-le-meur-deux-ans", "png"))
print("ok", len(order))
