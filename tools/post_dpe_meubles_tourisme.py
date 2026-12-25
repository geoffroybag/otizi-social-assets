#!/usr/bin/env python3
"""Carrousel « Actu » : DPE et meublés de tourisme, le calendrier (loi n° 2024-1039). Aujourd'hui : classe A à E pour les nouveaux meublés soumis à autorisation de changement d'usage ; 2034 : A à D en métropole ; calcul du DPE modifié au 1er janvier 2027 (coefficient de l'électricité 1,9 → 1,7). État au 25 décembre 2026. Légifrance non consulté (inaccessible) : sources service-public.gouv.fr."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from carrousel_lib import *

PROJ = work_dir("dpe-meubles-tourisme", "project")
N = 9
SRC_F2043 = "Source : service-public.gouv.fr, fiche « Meublé de tourisme » (F2043, vérifiée le 21 mai 2026)"
SRC_2034 = "Sources : service-public.gouv.fr, fiche F2043 (vérifiée le 21 mai 2026) et actualité « Locations touristiques » (mise à jour le 20 janv. 2025)"
SRC_MAIRE = "Source : service-public.gouv.fr, « Locations touristiques : de nouvelles règles en 2025 ? » (mise à jour le 20 janv. 2025)"
SRC_DPE = "Source : service-public.gouv.fr, fiche « Diagnostic de performance énergétique » (F16096)"
SRC_VALID = "Sources : service-public.gouv.fr, fiche F16096 · ministère de la Transition écologique, page « DPE » (mise à jour le 19 déc. 2025)"
SRC_DEUX = "Sources : ministère de la Transition écologique, page « DPE » (19 déc. 2025) · service-public.gouv.fr, fiche F2043 (21 mai 2026)"
slides = {}

slides["Main.dc.html"] = page("Couverture", category_pill("Actu", "actu"),
    f"""
    {title_boxes([("DPE et meublés", "white", 88), ("de tourisme :", "mint", 92), ("le vrai calendrier", "white", 78)])}
    <div>{para("Pas d'interdiction générale aujourd'hui, une échéance pour presque tous en 2034, et un mode de calcul qui change le 1er janvier 2027. Ce que disent les textes, et ce qu'ils ne disent pas.", 36, BODY, maxw=860)}
      <div style="width: 260px; height: 10px; border-radius: 5px; background: {ACCENT}; margin-top: 18px"></div></div>
    """,
    "L'actu des gîtes et chambres d'hôtes",
    f'<span style="display: inline-flex; align-items: center; gap: 10px; color: {INK}; font-weight: 900">Glisser {icon("arrow")}</span>',
    body_gap=44, cover=True)

slides["S1.dc.html"] = page("Aujourd'hui", f"2 / {N}",
    f"""
    {title_plain(["Aujourd'hui :", "qui est concerné ?"])}
    {para("Depuis la loi du 19 novembre 2024, le diagnostic de performance énergétique (DPE) entre dans la location touristique. Mais pas pour tout le monde.", 31)}
    {card("un logement nouvellement proposé en meublé de tourisme, dans une commune qui exige une autorisation de changement d'usage. Pour l'obtenir, il faut un DPE classé de A à E.", "Concerné dès maintenant :", light=True)}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {item("Un gîte dans une commune sans changement d'usage : aucune classe exigée pour l'instant", "yes")}
      {item("Un logement classé F ou G : pas d'autorisation de changement d'usage", "no")}
    </div>
    """,
    SRC_F2043, body_gap=26)

slides["S2.dc.html"] = page("2034", f"3 / {N}",
    f"""
    {title_plain(["2034 :", "de A à D"])}
    {stat("A à D", "le classement que le DPE d'un meublé de tourisme devra afficher en métropole à partir de 2034", 130)}
    {para("Outre-mer, le seuil reste de A à E. Et la règle ne vise plus seulement les nouveaux venus : la commune pourra demander son DPE à un meublé déjà existant.", 31)}
    {card("le logement que vous habitez et louez quelques semaines par an, votre résidence principale, n'est pas visé par ce seuil, d'après les sites spécialisés que nous avons lus. À confirmer auprès de votre mairie.", "Une exception annoncée :")}
    """,
    SRC_2034, body_gap=30)

slides["S3.dc.html"] = page("Le contrôle", f"4 / {N}",
    f"""
    {title_plain(["Qui contrôlera,", "et avec quoi ?"])}
    {para("À partir du 1er janvier 2034, le maire pourra demander au propriétaire le DPE en cours de validité de son meublé de tourisme.", 31)}
    {stat("100&nbsp;€", "par jour : l'astreinte prévue si le DPE n'est pas transmis", 130)}
    {stat("5&nbsp;000&nbsp;€", "au plus : l'amende pour un meublé loué en violation des règles du DPE", 104)}
    {para("Ce sont des plafonds, et ils ne s'appliquent pas avant 2034.", 28, MUTED)}
    """,
    SRC_MAIRE, body_gap=30)

slides["S4.dc.html"] = page("Le calcul change", f"5 / {N}",
    f"""
    {title_plain(["1er janvier 2027 :", "le calcul change"], 72)}
    {para("Le DPE convertit l'électricité consommée en « énergie primaire » avec un coefficient. Ce coefficient baisse pour la deuxième fois en deux ans.", 31)}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {card("2,3", "Jusqu'à fin 2025 :")}
      {card("1,9", "Depuis le 1er janvier 2026 :")}
      {card("1,7, d'après un arrêté du 19 août 2026", "À partir du 1er janvier 2027 :", light=True)}
    </div>
    {para("Pour un logement chauffé à l'électricité, la consommation calculée baisse : l'étiquette peut s'améliorer sans travaux. Pour le gaz, le fioul ou le bois, rien ne change.", 29)}
    """,
    SRC_DPE, body_gap=24)

slides["S5.dc.html"] = page("Validité", f"6 / {N}",
    f"""
    {title_plain(["Votre DPE est-il", "encore valable ?"])}
    {stat("10&nbsp;ans", "la durée de validité d'un DPE", 130)}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {item("Réalisé depuis le 1er juillet 2021 : valable dix ans", "yes")}
      {item("Réalisé avant le 1er juillet 2021 : il n'est plus valable", "no")}
    </div>
    {para("Le DPE est établi par un diagnostiqueur certifié. Un diagnostic fait aujourd'hui serait encore valable au début de 2034, et il vous dit dès maintenant si des travaux sont à prévoir.", 30)}
    """,
    SRC_VALID, body_gap=30)

slides["S6.dc.html"] = page("Deux calendriers", f"7 / {N}",
    f"""
    {title_plain(["Deux calendriers,", "à ne pas confondre"], 72)}
    <div style="display: flex; flex-direction: column; gap: 14px">
      {card("un logement classé G n'est plus « décent » depuis 2025, un F ne le sera plus en 2028, un E en 2034.", "La location à l'année :")}
      {card("de A à E pour une nouvelle autorisation de changement d'usage, puis de A à D en 2034.", "Le meublé de tourisme :", light=True)}
    </div>
    {para("« G interdit depuis 2025, F en 2028 » : on lit souvent ce calendrier à propos des meublés de tourisme. La fiche officielle la plus récente ne le reprend pas. En cas de doute, c'est votre mairie qui tranche.", 30)}
    """,
    SRC_DEUX, body_gap=30)

slides["S7.dc.html"] = page("Que faire", f"8 / {N}",
    f"""
    {title_plain(["Que faire", "d'ici là ?"])}
    {numbered([
        ("Retrouvez votre DPE", "et regardez sa date. Avant le 1er juillet 2021, il est périmé."),
        ("Chauffage électrique ?", "Demandez à un diagnostiqueur ce que le nouveau calcul change pour votre étiquette avant de lancer des travaux."),
        ("Classé E, F ou G ?", "Vous avez sept ans. Isolation, chauffage, ventilation : mieux vaut étaler les travaux hors saison."),
        ("Un projet de nouveau meublé ?", "Demandez à la mairie si elle exige une autorisation de changement d'usage."),
    ])}
    """,
    SRC_F2043, body_gap=28)

slides["S8.dc.html"] = page("À retenir", f"9 / {N}",
    f"""
    {title_plain(["À retenir"])}
    {numbered([
        ("Aujourd'hui :", "DPE de A à E pour un nouveau meublé soumis à autorisation de changement d'usage. Rien d'autre."),
        ("2034 :", "de A à D en métropole, DPE à fournir à la mairie sur demande."),
        ("1er janvier 2027 :", "le calcul devient plus favorable aux logements chauffés à l'électricité."),
        ("Chambres d'hôtes :", "ces règles visent les meublés de tourisme ; les textes lus ne citent pas les chambres d'hôtes."),
    ])}
    {para("Sources : loi n° 2024-1039 du 19 nov. 2024 · service-public.gouv.fr, fiches F2043 (vérifiée le 21 mai 2026) et F16096, actualité mise à jour le 20 janv. 2025 · ministère de la Transition écologique (19 déc. 2025). État au 25 décembre 2026.", 21, MUTED)}
    """,
    "Chaque semaine, ce qui change pour les gîtes et chambres d'hôtes",
    f'<span style="display: inline-flex; align-items: center; gap: 10px; color: {VIOLET}; font-weight: 900">Suivez-nous {icon("arrow")}</span>',
    body_gap=26)

order = list(slides.keys())
titles = ["1 · Couverture", "2 · Aujourd'hui", "3 · 2034", "4 · Le contrôle", "5 · Le calcul change", "6 · Validité", "7 · Deux calendriers", "8 · Que faire", "9 · À retenir"]
write_all(slides, PROJ)
json.dump(canvas_json("Carrousel DPE et meublés de tourisme", order, titles), open(PROJ + "/canvas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
render_all(PROJ, order, work_dir("dpe-meubles-tourisme", "png"))
print("ok", len(order))
