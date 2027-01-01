#!/usr/bin/env python3
"""Carrousel « Conseil » : gérer un avis injuste. Attendre, vérifier si l'avis enfreint les règles de la plateforme, signaler avec des preuves, répondre pour les lecteurs suivants, ne rien offrir en échange. Sans statistique. Règles citées : Airbnb, centre d'aide (articles n° 13, 32, 2673, 3582, lus le 1er janvier 2027, sans date de mise à jour affichée) ; Google, aide Fiche d'établissement (signaler un avis, répondre aux avis) ; service-public.gouv.fr, fiche F32079 « Diffamation » (vérifiée le 30 mars 2026). Booking.com Partner Hub et fiche DGCCRF sur les faux avis inaccessibles (403) : non cités. Exemple de réponse fictif."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from carrousel_lib import *

SLUG = "avis-injuste"
PROJ = work_dir(SLUG, "project")
N = 9
NOSRC = "Conseils pratiques, sans statistique"
SRC_13 = "Source : Airbnb, centre d'aide, « Commentaires pour les séjours » (article n° 13, lu le 1er janv. 2027)"
SRC_POL = "Source : Airbnb, centre d'aide, « Politique relative aux commentaires » (article n° 2673, lu le 1er janv. 2027)"
SRC_SIG = "Sources : Airbnb, centre d'aide, articles n° 2673 et n° 3582 · Google, aide Fiche d'établissement, « Signaler des avis » (lus le 1er janv. 2027)"
SRC_REP = "Sources : Airbnb, centre d'aide, article n° 32 · Google, aide Fiche d'établissement, « Répondre aux avis » (lus le 1er janv. 2027)"
SRC_DIFF = "Sources : Airbnb, centre d'aide, article n° 2673 · service-public.gouv.fr, fiche « Diffamation » (F32079, vérifiée le 30 mars 2026)"
slides = {}

slides["Main.dc.html"] = page("Couverture", category_pill("Conseil", "conseil"),
    f"""
    {title_boxes([("Un avis injuste ?", "white", 92), ("Respirez,", "mint", 104), ("puis répondez", "white", 92)])}
    <div>{para("Trois étoiles pour la pluie, un reproche que vous découvrez en ligne : cela arrive à tous les hôtes. Ce que les plateformes acceptent de retirer, ce qu'elles laissent, et la réponse qui rassure vos prochains clients.", 36, BODY, maxw=860)}
      <div style="width: 260px; height: 10px; border-radius: 5px; background: {ACCENT}; margin-top: 18px"></div></div>
    """,
    "Conseils pour les gîtes et chambres d'hôtes",
    f'<span style="display: inline-flex; align-items: center; gap: 10px; color: {INK}; font-weight: 900">Glisser {icon("arrow")}</span>',
    body_gap=44, cover=True)

slides["S1.dc.html"] = page("Attendre", f"2 / {N}",
    f"""
    {title_plain(["1. Ne répondez pas", "le soir même"])}
    {para("Un avis injuste touche : c'est votre maison, votre travail. La réponse écrite à chaud se voit, et elle reste en ligne bien plus longtemps que la colère.", 32)}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {item("Laissez passer une nuit", "yes")}
      {item("Relisez les messages échangés pendant le séjour", "yes")}
      {item("Cherchez ce qui est vrai dans le reproche, même s'il est mal dit", "yes")}
      {item("Répondre point par point, sur le ton du voyageur", "no")}
    </div>
    """,
    NOSRC, body_gap=28)

slides["S2.dc.html"] = page("Injuste n'est pas interdit", f"3 / {N}",
    f"""
    {title_plain(["2. Injuste ne veut pas", "dire supprimable"], 70)}
    {para("Sur Airbnb, voyageur et hôte ont quatorze jours après le départ pour écrire. Une fois publié, un commentaire reçu ne se modifie plus. Et la plateforme prévient :", 30)}
    {card("« Un commentaire ne sera pas supprimé au seul motif d'un désaccord ou d'une insatisfaction concernant la note. »", "La règle d'Airbnb :", light=True)}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {item("Une opinion (« la cuisine était exiguë ») reste en ligne", "no")}
      {item("Un quartier bruyant, la météo : l'avis reste aussi", "no")}
    </div>
    {para("Même logique chez Google : ne signalez pas un avis seulement parce qu'il vous déplaît.", 28, MUTED)}
    """,
    SRC_POL, body_gap=24)

slides["S3.dc.html"] = page("Ce qui peut être retiré", f"4 / {N}",
    f"""
    {title_plain(["3. Ce qu'Airbnb", "peut retirer"])}
    {para("La politique d'Airbnb liste les commentaires qui peuvent être supprimés :", 31)}
    {numbered([
        ("Le faux commentaire,", "qui ne correspond à aucune réservation réelle."),
        ("Le commentaire non pertinent,", "qui ne raconte pas le séjour de son auteur."),
        ("La pression :", "menacer d'un mauvais avis pour obtenir un remboursement ou un avantage."),
        ("Les représailles,", "et l'avis laissé pour nuire à un concurrent."),
        ("Le contenu discriminatoire,", "explicite, nuisible ou illégal."),
    ])}
    """,
    SRC_POL, body_gap=26)

slides["S4.dc.html"] = page("Signaler", f"5 / {N}",
    f"""
    {title_plain(["4. Signalez,", "preuves à l'appui"])}
    {para("Si l'avis entre dans l'une de ces cases, demandez son retrait : vous choisissez le motif, vous expliquez, vous joignez vos justificatifs.", 31)}
    {stat("2", "demandes de retrait au plus pour un même commentaire sur Airbnb : soignez la première", 130)}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {card("messages du séjour, photos datées, échanges où un avantage est réclamé.", "À joindre :", light=True)}
      {card("Airbnb annonce une réponse par e-mail, en général sous 48 heures.", "Le délai :")}
    </div>
    """,
    SRC_SIG, body_gap=24)

slides["S5.dc.html"] = page("Répondre", f"6 / {N}",
    f"""
    {title_plain(["5. Répondez pour", "ceux qui liront"])}
    {para("L'avis reste ? Il vous reste la réponse publique. Elle ne s'adresse pas à l'auteur : elle s'adresse au voyageur qui hésite, dans six mois, devant votre annonce.", 31)}
    {numbered([
        ("Remerciez,", "sans ironie."),
        ("Reconnaissez", "ce qui est exact."),
        ("Rétablissez un fait,", "un seul, avec une date ou un élément vérifiable."),
        ("Dites ce qui a changé", "depuis, s'il y a lieu."),
    ])}
    {para("Sur Airbnb, la réponse est publiée immédiatement : relisez-la avant d'envoyer.", 28, MUTED)}
    """,
    SRC_REP, body_gap=24)

slides["S6.dc.html"] = page("Un exemple", f"7 / {N}",
    f"""
    {title_plain(["Un exemple", "de réponse"])}
    {card("« Ménage bâclé, on ne reviendra pas. »", "L'avis :")}
    {card("« Merci d'avoir pris le temps d'écrire. Vous nous aviez signalé des traces sur la plaque de cuisson le soir de votre arrivée : nous sommes passés la nettoyer le lendemain matin, et nous aurions dû le voir avant vous. Depuis, la cuisine est contrôlée avec une liste avant chaque arrivée. »", "La réponse :", light=True)}
    {para("Exemple inventé. Quatre phrases, un fait daté, aucune attaque : le lecteur se fait son idée.", 28, MUTED)}
    """,
    "Exemple fictif, sans statistique", body_gap=28)

slides["S7.dc.html"] = page("À ne pas faire", f"8 / {N}",
    f"""
    {title_plain(["6. Ce qu'il ne faut", "jamais faire"])}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {item("Offrir une remise ou un remboursement contre un avis modifié", "no")}
      {item("Faire pression sur le voyageur pour influencer son commentaire", "no")}
      {item("Publier des données personnelles dans votre réponse", "no")}
    </div>
    {para("Airbnb interdit d'échanger un commentaire contre « une contrepartie de valeur », et peut aller jusqu'à suspendre l'annonce ou le compte.", 30)}
    {card("un fait précis et faux, qui porte atteinte à votre réputation, peut relever de la diffamation. Le délai pour porter plainte est de trois mois : parlez-en à un avocat.", "En dernier recours :", light=True)}
    """,
    SRC_DIFF, body_gap=24)

slides["S8.dc.html"] = page("À retenir", f"9 / {N}",
    f"""
    {title_plain(["À retenir"])}
    {numbered([
        ("Attendez", "une nuit avant d'écrire."),
        ("Vérifiez", "si l'avis enfreint les règles de la plateforme : un désaccord ne suffit pas."),
        ("Signalez", "avec des preuves, si c'est le cas."),
        ("Répondez", "en quatre phrases, pour vos prochains clients."),
        ("N'offrez rien", "en échange d'un avis modifié."),
    ])}
    {para("Conseils sans statistique. Règles citées : centre d'aide d'Airbnb (articles n° 13, 32, 2673 et 3582) et aide Google Fiche d'établissement, lus le 1er janvier 2027 ; service-public.gouv.fr, fiche F32079 (vérifiée le 30 mars 2026). Les règles de Booking.com n'ont pas pu être consultées.", 21, MUTED)}
    """,
    "Chaque semaine, des conseils pour les gîtes et chambres d'hôtes",
    f'<span style="display: inline-flex; align-items: center; gap: 10px; color: {VIOLET}; font-weight: 900">Suivez-nous {icon("arrow")}</span>',
    body_gap=24)

order = list(slides.keys())
titles = ["1 · Couverture", "2 · Attendre", "3 · Injuste n'est pas interdit", "4 · Ce qui peut être retiré", "5 · Signaler", "6 · Répondre", "7 · Un exemple", "8 · À ne pas faire", "9 · À retenir"]
write_all(slides, PROJ)
json.dump(canvas_json("Carrousel gérer un avis injuste", order, titles), open(PROJ + "/canvas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
render_all(PROJ, order, work_dir(SLUG, "png"))
print("ok", len(order))
