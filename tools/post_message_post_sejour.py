#!/usr/bin/env python3
"""Carrousel « Conseil » : le message d'après-séjour qui fait revenir les voyageurs en direct (moment, structure, modèle, règles CNIL, pièges)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from carrousel_lib import *

PROJ = work_dir("message-post-sejour", "project")
N = 9
SRC_COM = "Sources : Toutsurmesfinances (28 oct. 2026, Airbnb 15,5 % côté hôte) · Smoobu, guide des commissions (Booking.com 15 % en moyenne)"
SRC_CNIL = "Source : CNIL, « Communications par voie électronique aux prospects et clients » et « La prospection commerciale par courrier électronique » (10 juin 2026)"
SRC_DMA = "Sources : Commission européenne, DMA : Booking.com soumis aux obligations depuis le 14 nov. 2024 ; fiche du 28 sept. 2026 sur la liberté des prix"
NOSRC = "Conseil · gîtes et chambres d'hôtes"
slides = {}

slides["Main.dc.html"] = page("Couverture", category_pill("Conseil", "conseil"),
    f"""
    {title_boxes([("Le message", "white", 100), ("d'après-séjour", "mint", 84), ("qui fait revenir", "white", 70)])}
    <div>{para("Vos anciens voyageurs sont les réservations directes les moins chères à obtenir. Un seul message, envoyé au bon moment, avec les bons mots, et dans les règles. Modèle inclus.", 36, BODY, maxw=860)}
      <div style="width: 260px; height: 10px; border-radius: 5px; background: {ACCENT}; margin-top: 18px"></div></div>
    """,
    "Conseils pour les gîtes et chambres d'hôtes",
    f'<span style="display: inline-flex; align-items: center; gap: 10px; color: {INK}; font-weight: 900">Glisser {icon("arrow")}</span>',
    body_gap=44, cover=True)

slides["S1.dc.html"] = page("Le client qui revient", f"2 / {N}",
    f"""
    {title_plain(["Le client qui revient", "ne vous coûte rien"])}
    {para("Un voyageur qui a déjà dormi chez vous connaît la maison, le chemin, votre prénom. S'il revient par votre site plutôt que par la plateforme où il vous a trouvé, la commission disparaît.", 31)}
    {stat("15 %", "environ : la commission d'une réservation par plateforme. Airbnb facture 15,5 % à l'hôte depuis le 13 octobre 2026 ; Booking.com prélève 15 % en moyenne.", 120)}
    {card("c'est près de 120 € qui restent chez vous au lieu de partir en commission. Et le client, lui, ne paie pas plus cher.", "Sur un séjour de 800 €,", light=True)}
    """,
    SRC_COM, body_gap=30)

slides["S2.dc.html"] = page("Le bon moment", f"3 / {N}",
    f"""
    {title_plain(["Le bon moment :", "entre 24 et 72 heures"])}
    {para("Pas le jour du départ : vos hôtes sont sur la route, le message se perd. Pas trois mois plus tard : le séjour est loin, le nom de la maison aussi.", 31)}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {item("Le lendemain ou le surlendemain : le souvenir est frais, l'envie de laisser un avis aussi", "yes")}
      {item("Un seul message, pas une série : vous n'êtes pas une compagnie aérienne", "yes")}
      {item("Le même message pour tout le monde, sans le prénom ni un détail du séjour : il finit dans la corbeille", "no")}
    </div>
    {para("Le message d'après-séjour n'est pas une newsletter. C'est la suite d'une conversation que vous avez eue en vrai.", 29, MUTED)}
    """,
    NOSRC, body_gap=30)

slides["S3.dc.html"] = page("Les 5 ingrédients", f"4 / {N}",
    f"""
    {title_plain(["Les 5 ingrédients", "du message"])}
    {numbered([
        ("Un merci personnel :", "le prénom, et un détail vrai du séjour (la randonnée, le chien, la pluie du mardi)."),
        ("La demande d'avis :", "un lien direct vers la page où le laisser, une phrase, pas un paragraphe."),
        ("L'invitation à revenir en direct :", "l'adresse de votre site et un avantage concret, réservé au direct."),
        ("Une porte de sortie :", "une ligne pour dire qu'on ne veut plus recevoir vos messages."),
        ("Votre signature :", "prénom, téléphone. Un humain écrit à un humain."),
    ])}
    """,
    NOSRC, body_gap=30)

slides["S4.dc.html"] = page("Le modèle", f"5 / {N}",
    f"""
    {title_plain(["Le modèle,", "à adapter"])}
    {card("Bonjour Claire et Thomas,<br><br>Merci pour ces trois jours à la Grange. On espère que la randonnée du Pic a tenu ses promesses malgré la pluie du mardi.<br><br>Si vous avez deux minutes, votre avis nous aide beaucoup : [lien].<br><br>Et si l'envie vous reprend, réservez directement sur [votre site] : vous y trouvez notre meilleur tarif, et nous gardons une bouteille au frais pour votre retour.<br><br>À bientôt,<br>Marie · 06 00 00 00 00<br><br><span style='font-size: 24px'>Pour ne plus recevoir nos messages, répondez simplement « stop ».</span>", light=True)}
    {para("Six phrases, un lien, un avantage, une porte de sortie. Tout le reste est du bruit.", 29, MUTED)}
    """,
    NOSRC, body_gap=28)

slides["S5.dc.html"] = page("Ce que la loi permet", f"6 / {N}",
    f"""
    {title_plain(["Ce que la loi", "vous permet"])}
    {para("Écrire à un ancien client pour lui proposer un nouveau séjour, c'est de la prospection commerciale. La CNIL l'autorise sans consentement préalable à une condition : la personne est déjà cliente, et vous lui proposez un service similaire, de la même entreprise.", 31)}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {item("Le voyageur a été informé, au moment où vous avez collecté son adresse, que vous pourriez lui écrire", "yes")}
      {item("Il peut s'opposer facilement, à la collecte et dans chaque message", "yes")}
      {item("Quelqu'un qui a seulement demandé un devis, sans séjourner : il faut son accord explicite", "no")}
    </div>
    """,
    SRC_CNIL, body_gap=28)

slides["S6.dc.html"] = page("Les trois pièges", f"7 / {N}",
    f"""
    {title_plain(["Les trois pièges", "qui coûtent cher"])}
    {numbered([
        ("La promo déguisée :", "un « message de service » qui glisse une offre devient de la prospection aux yeux de la CNIL. La qualification dépend de l'objectif du message, pas de son titre."),
        ("Le refus impossible :", "sans moyen simple de dire stop, le message est hors règles, même adressé à un client."),
        ("La case précochée :", "l'acceptation des conditions générales ne vaut pas consentement. Une case cochée d'avance non plus."),
    ])}
    {para("La CNIL a réécrit ses fiches le 10 juin 2026 : transactionnel, relationnel et prospection y sont désormais distingués noir sur blanc.", 27, MUTED)}
    """,
    SRC_CNIL, body_gap=30)

slides["S7.dc.html"] = page("Rendez le direct facile", f"8 / {N}",
    f"""
    {title_plain(["Rendez le retour", "en direct facile"])}
    {para("Le message ne sert à rien si, derrière, réserver chez vous est plus compliqué que sur une plateforme.", 31)}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {item("Un lien direct vers votre calendrier et vos prix, pas vers une page d'accueil", "yes")}
      {item("Un avantage réservé au direct : tarif, arrivée anticipée, petit-déjeuner, bouteille", "yes")}
      {item("Les mêmes dates ouvertes que sur les plateformes, et une réponse dans la journée", "yes")}
    </div>
    {card("depuis le 14 novembre 2024, Booking.com ne peut plus vous imposer la parité : vous êtes libre de proposer un meilleur prix sur votre propre site.", "Vos prix sont libres :")}
    """,
    SRC_DMA, body_gap=26)

slides["S8.dc.html"] = page("À retenir", f"9 / {N}",
    f"""
    {title_plain(["La check-list", "du message"])}
    {numbered([
        ("Quand :", "entre 24 et 72 heures après le départ, une seule fois."),
        ("Quoi :", "un merci personnel, la demande d'avis, le lien direct, un avantage, une porte de sortie."),
        ("Règles :", "client ayant séjourné, informé à la collecte, possibilité de refus dans chaque message."),
        ("Derrière :", "un calendrier en ligne à jour et un vrai avantage au direct."),
    ])}
    {para("Sources : CNIL, fiches « Communications par voie électronique aux prospects et clients » et « La prospection commerciale par courrier électronique, SMS-MMS et automate d'appel » (10 juin 2026) · Toutsurmesfinances, 28 oct. 2026 · Smoobu, guide des commissions · Commission européenne, DMA (14 nov. 2024 ; fiche du 28 sept. 2026). Sans statistique : aucune étude publique ne mesure le taux de retour après un tel message.", 21, MUTED)}
    """,
    "Chaque semaine, ce qui change pour les gîtes et chambres d'hôtes",
    f'<span style="display: inline-flex; align-items: center; gap: 10px; color: {VIOLET}; font-weight: 900">Suivez-nous {icon("arrow")}</span>',
    body_gap=26)

order = list(slides.keys())
titles = ["1 · Couverture", "2 · Le client qui revient", "3 · Le bon moment", "4 · Les 5 ingrédients", "5 · Le modèle", "6 · Ce que la loi permet", "7 · Les trois pièges", "8 · Rendez le direct facile", "9 · Check-list"]
write_all(slides, PROJ)
json.dump(canvas_json("Carrousel message d'après-séjour", order, titles), open(PROJ + "/canvas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
render_all(PROJ, order, work_dir("message-post-sejour", "png"))
print("ok", len(order))
