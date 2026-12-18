#!/usr/bin/env python3
"""Carrousel « Conseil » : les micro-doutes qui font quitter le site d'un hébergeur pour une plateforme (prix final, disponibilité, annulation, paiement, qui est derrière, réponse) et comment les lever. Idée de Geoffroy (4 nov. 2026). Sans statistique."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from carrousel_lib import *

PROJ = work_dir("micro-doutes", "project")
N = 9
NOSRC = "Conseil · gîtes et chambres d'hôtes"
slides = {}

slides["Main.dc.html"] = page("Couverture", category_pill("Conseil", "conseil"),
    f"""
    {title_boxes([("Les micro-doutes", "white", 92), ("qui envoient vos clients", "mint", 66), ("sur une plateforme", "white", 80)])}
    <div>{para("Un voyageur ne quitte pas votre site parce qu'il est en panne. Il le quitte pour une petite hésitation, au moment de payer. Six doutes qui coûtent des réservations directes, et comment les lever.", 36, BODY, maxw=860)}
      <div style="width: 260px; height: 10px; border-radius: 5px; background: {ACCENT}; margin-top: 18px"></div></div>
    """,
    "Conseils pour les gîtes et chambres d'hôtes",
    f'<span style="display: inline-flex; align-items: center; gap: 10px; color: {INK}; font-weight: 900">Glisser {icon("arrow")}</span>',
    body_gap=44, cover=True)

slides["S1.dc.html"] = page("Ce n'est pas une panne", f"2 / {N}",
    f"""
    {title_plain(["Ce n'est pas", "une panne, c'est un doute"], 70)}
    {para("Le voyageur a trouvé votre site, aimé les photos, choisi ses dates. Puis une question reste sans réponse. Il ouvre un autre onglet, « juste pour vérifier ».", 32)}
    {card("sur une plateforme, il connaît le chemin : le prix final, les conditions, le paiement. Chez vous, il le découvre. Chaque flou le renvoie vers ce qu'il connaît.", "Pourquoi il part :", light=True)}
    {para("Ces doutes sont petits, et presque toujours les mêmes. En voici six.", 30, MUTED)}
    """,
    NOSRC, body_gap=32)

slides["S2.dc.html"] = page("Le prix final", f"3 / {N}",
    f"""
    {title_plain(["1 · « C'est combien,", "au final ? »"], 74)}
    {para("Un prix par nuit ne suffit pas. Le voyageur veut le total de son séjour, et il se méfie de ce qui s'ajoute à la dernière étape.", 31)}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {item("« À partir de 95 € la nuit », sans plus de détail", "no")}
      {item("Le total pour ses dates, dès qu'il les choisit", "yes")}
      {item("Ménage, draps, taxe de séjour : compris ou chiffrés, avant de payer", "yes")}
      {item("Le montant de l'acompte et la date du solde", "yes")}
    </div>
    """,
    NOSRC, body_gap=28)

slides["S3.dc.html"] = page("La disponibilité", f"4 / {N}",
    f"""
    {title_plain(["2 · « Est-ce vraiment", "libre ? »"], 74)}
    {para("Un calendrier qui semble figé, ou un formulaire de « demande de disponibilité », et le voyageur comprend qu'il devra attendre une réponse.", 31)}
    <div style="display: flex; flex-direction: column; gap: 14px">
      {card("ailleurs, il réserve en deux minutes. Une demande sans réponse immédiate est une invitation à continuer ses recherches.", "Le doute :")}
      {card("un calendrier à jour, synchronisé avec vos plateformes, et une confirmation dès la réservation. Si vous tenez à valider chaque demande, annoncez votre délai de réponse.", "Ce qui rassure :", light=True)}
    </div>
    """,
    NOSRC, body_gap=30)

slides["S4.dc.html"] = page("L'annulation", f"5 / {N}",
    f"""
    {title_plain(["3 · « Et si je dois", "annuler ? »"], 74)}
    {para("C'est la question qu'on n'ose pas poser. Si la réponse est cachée dans des conditions générales, le voyageur imagine le pire.", 31)}
    {numbered([
        ("Écrivez la règle en une phrase,", "près du bouton de réservation : « Annulation gratuite jusqu'à 30 jours avant l'arrivée. »"),
        ("Donnez les dates,", "pas seulement les délais : « jusqu'au 14 juin »."),
        ("Dites ce qui se passe ensuite :", "ce qui est remboursé, ce qui est conservé, et sous combien de temps."),
    ])}
    {para("L'exemple est fictif : la bonne règle est celle que vous appliquez vraiment.", 26, MUTED)}
    """,
    NOSRC, body_gap=26)

slides["S5.dc.html"] = page("Le paiement", f"6 / {N}",
    f"""
    {title_plain(["4 · « Mon paiement", "est-il protégé ? »"], 74)}
    {para("Payer plusieurs centaines d'euros sur un site qu'on découvre demande de la confiance. Elle tient à peu de choses.", 31)}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {item("« Envoyez-nous un chèque ou un virement »", "no")}
      {item("Le paiement par carte, sur une page sécurisée", "yes")}
      {item("Un reçu et une confirmation par e-mail, tout de suite", "yes")}
      {item("Un contrat ou des conditions lisibles avant de payer", "yes")}
    </div>
    {para("Le virement convient à vos habitués. Pour un premier séjour, la carte rassure.", 28, MUTED)}
    """,
    NOSRC, body_gap=28)

slides["S6.dc.html"] = page("Qui est derrière", f"7 / {N}",
    f"""
    {title_plain(["5 · « Qui est", "derrière ce site ? »"], 74)}
    {para("Une plateforme affiche des centaines d'avis. Votre site doit prouver autrement que la maison existe, et que quelqu'un y répond.", 31)}
    {numbered([
        ("Un prénom, un visage,", "quelques lignes sur vous : on réserve plus facilement chez quelqu'un."),
        ("Une adresse et un téléphone", "visibles, pas seulement un formulaire."),
        ("Des avis de vrais clients,", "avec leur prénom et la date du séjour."),
        ("Des photos récentes", "et des mentions légales complètes."),
    ])}
    """,
    NOSRC, body_gap=28)

slides["S7.dc.html"] = page("La réponse", f"8 / {N}",
    f"""
    {title_plain(["6 · « Est-ce qu'on", "va me répondre ? »"], 74)}
    {para("Une question envoyée le soir, restée sans réponse le lendemain matin : entre-temps, le voyageur a réservé ailleurs.", 31)}
    <div style="display: flex; flex-direction: column; gap: 14px">
      {card("les réponses aux questions qui reviennent, écrites sur la page : draps, parking, animaux, heure d'arrivée.", "D'abord :", light=True)}
      {card("un accusé de réception automatique, qui dit quand vous répondrez.", "Ensuite :")}
      {card("des réponses toutes prêtes pour les demandes courantes, à personnaliser en une ligne.", "Enfin :")}
    </div>
    """,
    NOSRC, body_gap=30)

slides["S8.dc.html"] = page("Le test", f"9 / {N}",
    f"""
    {title_plain(["Le test", "des dix minutes"])}
    {para("Demandez à un proche de réserver sur votre site, depuis son téléphone, sans l'aider. Notez chaque endroit où il hésite.", 30)}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {item("Le total du séjour s'affiche avant le paiement", "yes")}
      {item("Le calendrier est à jour, la réservation est confirmée tout de suite", "yes")}
      {item("La règle d'annulation tient en une phrase", "yes")}
      {item("Le paiement par carte est possible", "yes")}
      {item("On voit qui vous êtes et comment vous joindre", "yes")}
    </div>
    {para("Conseils tirés de la pratique, sans statistique. Les exemples sont fictifs.", 22, MUTED)}
    """,
    "Chaque semaine, des conseils pour les gîtes et chambres d'hôtes",
    f'<span style="display: inline-flex; align-items: center; gap: 10px; color: {VIOLET}; font-weight: 900">Suivez-nous {icon("arrow")}</span>',
    body_gap=24)

order = list(slides.keys())
titles = ["1 · Couverture", "2 · Un doute, pas une panne", "3 · Le prix final", "4 · La disponibilité", "5 · L'annulation", "6 · Le paiement", "7 · Qui est derrière", "8 · La réponse", "9 · Le test"]
write_all(slides, PROJ)
json.dump(canvas_json("Carrousel micro-doutes", order, titles), open(PROJ + "/canvas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
render_all(PROJ, order, work_dir("micro-doutes", "png"))
print("ok", len(order))
