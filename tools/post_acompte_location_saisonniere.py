#!/usr/bin/env python3
"""Carrousel « Actu » : l'acompte d'une location saisonnière, 25 % et douze mois, mais pour qui ? Article 68 du décret n° 72-678 (décret d'application de la loi Hoguet), modifié par le décret n° 2026-121 du 20 février 2026 : versement au plus tôt douze mois avant la remise des clés (six auparavant), 25 % du loyer au plus, solde exigible un mois au plus tôt avant l'entrée. Texte lu dans la question écrite n° 08087 du Sénat (19 mars 2026) ; réponses ministérielles des 5 fév. et 30 juil. 2026. La règle vise les intermédiaires professionnels ; la fiche service-public F2045 (location en direct, vérifiée le 20 août 2026) ne cite ni plafond ni délai. Légifrance et la fiche DGCCRF inaccessibles : date exacte d'entrée en vigueur non citée (sources secondaires divergentes). État au 1er janvier 2027."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from carrousel_lib import *

SLUG = "acompte-location-saisonniere"
PROJ = work_dir(SLUG, "project")
N = 9
SRC_ART68 = "Source : article 68 du décret n° 72-678 du 20 juil. 1972, cité dans la question écrite n° 08087 (JO Sénat, 19 mars 2026)"
SRC_DECRET = "Sources : décret n° 2026-121 du 20 fév. 2026 (art. 3) · réponses ministérielles, JO Sénat des 5 fév. et 30 juil. 2026"
SRC_CHAMP = "Sources : question écrite n° 06222 et réponse (JO Sénat, 2 oct. 2025 et 5 fév. 2026) · service-public.gouv.fr, fiche F2045 (vérifiée le 20 août 2026)"
SRC_SP = "Source : service-public.gouv.fr, fiche « Location de vacances entre particuliers » (F2045, vérifiée le 20 août 2026)"
SRC_ANIL = "Sources : service-public.gouv.fr, fiche F2045 (vérifiée le 20 août 2026) · ANIL, « Location de vacances » (à jour au 14 juil. 2026)"
SRC_REP = "Source : réponse du ministère chargé du Tourisme aux questions écrites n° 08087 et n° 08948 (JO Sénat, 30 juil. 2026)"
slides = {}

slides["Main.dc.html"] = page("Couverture", category_pill("Actu", "actu"),
    f"""
    {title_boxes([("Acompte :", "white", 104), ("25 %, douze mois", "mint", 84), ("mais pour qui ?", "white", 84)])}
    <div>{para("Les réservations de l'été arrivent. Depuis un décret de février 2026, l'acompte d'une location saisonnière peut être encaissé un an à l'avance. La règle, son plafond, et ceux qu'elle concerne vraiment.", 36, BODY, maxw=860)}
      <div style="width: 260px; height: 10px; border-radius: 5px; background: {ACCENT}; margin-top: 18px"></div></div>
    """,
    "L'actu des gîtes et chambres d'hôtes",
    f'<span style="display: inline-flex; align-items: center; gap: 10px; color: {INK}; font-weight: 900">Glisser {icon("arrow")}</span>',
    body_gap=44, cover=True)

slides["S1.dc.html"] = page("La règle", f"2 / {N}",
    f"""
    {title_plain(["La règle,", "en trois chiffres"])}
    {stat("25&nbsp;%", "du loyer total : le maximum qui peut être versé à la réservation", 130)}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {card("avant la remise des clés : pas de versement plus tôt.", "Douze mois", light=True)}
      {card("avant l'entrée dans les lieux : le solde ne peut pas être exigé plus tôt.", "Un mois")}
    </div>
    {para("Ces trois limites figurent dans l'article 68 d'un décret de 1972, celui qui applique la loi Hoguet.", 29, MUTED)}
    """,
    SRC_ART68, body_gap=28)

slides["S2.dc.html"] = page("Ce qui a changé", f"3 / {N}",
    f"""
    {title_plain(["Ce qui a changé", "en 2026"])}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {card("pas de versement plus de six mois avant la remise des clés.", "Avant :")}
      {card("douze mois. Un séjour d'août 2027 peut être réservé, acompte versé, dès août 2026.", "Depuis le décret du 20 février 2026 :", light=True)}
    </div>
    {para("Le plafond de 25 % et la règle du solde n'ont pas bougé.", 31)}
    {para("Pourquoi ce changement ? Les séjours se réservent de plus en plus tôt, et la règle des six mois ne reflétait plus, selon le ministère, « les pratiques actuelles de réservation ».", 30)}
    """,
    SRC_DECRET, body_gap=28)

slides["S3.dc.html"] = page("Pour qui", f"4 / {N}",
    f"""
    {title_plain(["Mais la règle", "vise qui ?"])}
    {para("La loi Hoguet encadre les professionnels de l'immobilier qui louent pour le compte d'autrui. Au Sénat, la règle a été résumée ainsi : elle « interdit aux intermédiaires » de percevoir un acompte trop tôt.", 30)}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {item("Une agence ou une centrale de réservation encaisse pour vous : la règle s'applique", "yes")}
      {item("Vous louez en direct : la fiche officielle sur la location entre particuliers ne cite ni plafond, ni délai", "no")}
    </div>
    {para("Et les plateformes ? Elles opèrent « souvent » hors du champ de cette loi, écrit le ministère.", 29, MUTED)}
    """,
    SRC_CHAMP, body_gap=26)

slides["S4.dc.html"] = page("En direct", f"5 / {N}",
    f"""
    {title_plain(["En direct :", "le contrat décide"])}
    {para("« Le loueur peut exiger du client qu'il lui verse une partie du prix de la location » : la fiche officielle n'en dit pas plus sur le montant. C'est donc votre contrat qui fixe la règle.", 31)}
    {numbered([
        ("Le montant", "versé à la réservation, en euros et pas seulement en pourcentage."),
        ("La nature de la somme :", "arrhes ou acompte. Le mot change tout en cas d'annulation."),
        ("La date du solde", "et le moyen de paiement."),
        ("Le dépôt de garantie,", "s'il y en a un : son montant, son mode et son délai de restitution."),
    ])}
    """,
    SRC_SP, body_gap=26)

slides["S5.dc.html"] = page("Arrhes ou acompte", f"6 / {N}",
    f"""
    {title_plain(["Arrhes ou acompte :", "le mot qui compte"], 70)}
    <div style="display: flex; flex-direction: column; gap: 14px">
      {card("chacun peut renoncer. Le client qui annule les abandonne ; le loueur qui annule en restitue le double.", "Des arrhes :", light=True)}
      {card("chacun est engagé. Le client qui annule doit tout le prix, sauf si le logement a pu être reloué ; le loueur qui annule rembourse et indemnise.", "Un acompte :")}
    </div>
    {para("Dans les deux cas, la force majeure fait exception. Et pour un loueur professionnel, une somme que le contrat ne qualifie pas est considérée comme des arrhes.", 29)}
    """,
    SRC_ANIL, body_gap=28)

slides["S6.dc.html"] = page("Et après", f"7 / {N}",
    f"""
    {title_plain(["Ira-t-on", "plus loin ?"])}
    {para("Des questions écrites ont été posées au Sénat au printemps 2026 sur ce délai. Le ministère chargé du Tourisme a répondu le 30 juillet.", 31)}
    {card("« Il n'est pas envisagé, à ce stade, de modifier à nouveau ce dispositif réglementaire. »", "La réponse :", light=True)}
    {para("Son argument : les douze mois sont « une évolution proportionnée », et une période plus longue « accroît la probabilité d'une défaillance de l'opérateur » qui a encaissé la somme.", 30)}
    {para("Autrement dit : un acompte versé très tôt est un risque pour le client.", 29, MUTED)}
    """,
    SRC_REP, body_gap=28)

slides["S7.dc.html"] = page("En pratique", f"8 / {N}",
    f"""
    {title_plain(["Pour vos", "réservations 2027"])}
    {numbered([
        ("Une agence ou une centrale loue pour vous ?", "Vérifiez que son contrat suit la règle : 25 % au plus, douze mois au plus tôt."),
        ("Vous louez en direct ?", "Écrivez le montant, le mot (arrhes ou acompte) et la date du solde dans le contrat."),
        ("Gardez une somme raisonnable.", "Le client qui réserve un an à l'avance vous fait confiance : 25 % reste un repère lisible."),
        ("Ouvrez votre calendrier", "assez loin pour prendre ces réservations anticipées."),
    ])}
    """,
    "Conseils pratiques à partir des textes cités, sans statistique", body_gap=28)

slides["S8.dc.html"] = page("À retenir", f"9 / {N}",
    f"""
    {title_plain(["À retenir"])}
    {numbered([
        ("25 %, douze mois, un mois :", "le versement à la réservation, son délai, et celui du solde."),
        ("Depuis février 2026,", "douze mois au lieu de six. Pas de nouveau changement prévu."),
        ("La règle vise les intermédiaires", "professionnels. En direct, c'est le contrat qui décide."),
        ("Arrhes ou acompte :", "écrivez le mot, il fixe les conséquences d'une annulation."),
    ])}
    {para("Sources : décret n° 72-678 du 20 juil. 1972 (art. 68), modifié par le décret n° 2026-121 du 20 fév. 2026 · JO Sénat, questions écrites n° 06222, 08087 et 08948 et leurs réponses (5 fév. et 30 juil. 2026) · service-public.gouv.fr, fiche F2045 (vérifiée le 20 août 2026) · ANIL (14 juil. 2026). Les textes lus portent sur la location saisonnière ; ils ne citent pas les chambres d'hôtes. État au 1er janvier 2027.", 21, MUTED)}
    """,
    "Chaque semaine, ce qui change pour les gîtes et chambres d'hôtes",
    f'<span style="display: inline-flex; align-items: center; gap: 10px; color: {VIOLET}; font-weight: 900">Suivez-nous {icon("arrow")}</span>',
    body_gap=24)

order = list(slides.keys())
titles = ["1 · Couverture", "2 · La règle", "3 · Ce qui a changé", "4 · Pour qui", "5 · En direct", "6 · Arrhes ou acompte", "7 · Et après", "8 · En pratique", "9 · À retenir"]
write_all(slides, PROJ)
json.dump(canvas_json("Carrousel acompte de location saisonnière", order, titles), open(PROJ + "/canvas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
render_all(PROJ, order, work_dir(SLUG, "png"))
print("ok", len(order))
