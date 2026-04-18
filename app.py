from flask import Flask, request, jsonify
from flask_cors import CORS
import random

app = Flask(__name__)
CORS(app)

# ─── Sector detection logic ────────────────────────────────────────────────────

SECTOR_KEYWORDS = {
    "beaute": ["wig", "hair", "cheveux", "beaute", "beauty", "coiffure", "nail", "ongle",
                "makeup", "maquillage", "skincare", "skin", "cosmetic", "cosmetique", "lash", "cil"],
    "mode": ["fashion", "mode", "vetement", "clothes", "clothing", "boutique", "dress",
              "robe", "chaussure", "shoe", "accessoire", "sac", "bag", "style"],
    "food": ["food", "restaurant", "cuisine", "traiteur", "chef", "repas", "meal", "snack",
              "cake", "gateau", "patisserie", "boulangerie", "fastfood", "burger", "pizza"],
    "tech": ["tech", "digital", "app", "software", "logiciel", "code", "dev", "it",
              "informatique", "web", "data", "ia", "ai", "cloud", "saas"],
    "sante": ["sante", "health", "bien-etre", "wellness", "fitness", "sport", "gym",
               "medecin", "clinic", "pharmacie", "yoga", "massage", "spa"],
    "education": ["education", "formation", "cours", "school", "ecole", "tuteur", "coaching",
                   "apprendre", "learn", "training", "certification", "academy"],
    "immobilier": ["immobilier", "real estate", "maison", "appartement", "location",
                    "vente", "agence", "property", "logement"],
    "commerce": ["shop", "store", "magasin", "commerce", "vente", "achat", "import",
                  "export", "grossiste", "retail", "wholesale", "market"],
}

SECTOR_PROFILES = {
    "beaute": {
        "label": "Beaute & Bien-etre",
        "audience": "Femmes 18-40 ans, passionnees de beaute et soins personnels",
        "platforms": ["Instagram", "TikTok", "Pinterest"],
        "tone": "Inspirant, chaleureux et authentique",
        "strengths": ["Marche en forte croissance", "Forte affinite visuelle", "Communaute engagee"],
        "weaknesses": ["Forte concurrence", "Necessite une coherence visuelle elevee", "Confiance difficile a construire"],
        "content_ideas": ["Tutoriels avant/apres", "Routines beaute filmees", "Temoignages clients", "Coulisses de preparation"],
        "campaign": "Lancement d'une collection saisonniere avec code promo exclusif pour abonnes",
        "frequency": "5 a 7 publications par semaine",
        "kpi": ["Taux d'engagement Instagram", "Vues TikTok", "Sauvegardes de posts"],
    },
    "mode": {
        "label": "Mode & Accessoires",
        "audience": "Jeunes adultes 20-35 ans, sensibles aux tendances et a l'expression personnelle",
        "platforms": ["Instagram", "TikTok", "Pinterest"],
        "tone": "Tendance, affirme et aspirationnel",
        "strengths": ["Fort potentiel viral", "Storytelling visuel puissant", "Renouvellement frequent du catalogue"],
        "weaknesses": ["Cycle de tendances rapide", "Prix tres concurrentiel", "Fidelisation complexe"],
        "content_ideas": ["Lookbooks saisonniers", "Styling en video courte", "Collabs influenceurs", "Derriere la creation"],
        "campaign": "Campagne 'New In' avec compte a rebours et acces prive pour abonnes newsletter",
        "frequency": "4 a 6 publications par semaine",
        "kpi": ["Taux de clic sur produits", "Sauvegardes Instagram", "Partages TikTok"],
    },
    "food": {
        "label": "Restauration & Gastronomie",
        "audience": "Locaux et foodies 25-50 ans, cherchant experience et qualite",
        "platforms": ["Instagram", "Facebook", "TikTok"],
        "tone": "Genereux, convivial et sensoriel",
        "strengths": ["Contenu tres partageable", "Experience locale valorisee", "Emotion forte autour du repas"],
        "weaknesses": ["Dependance a la localisation", "Critiques publiques visibles", "Saisonnalite"],
        "content_ideas": ["Recettes filmees en 60s", "Photos de plats professionnelles", "Avis clients mis en scene", "Challenges culinaires"],
        "campaign": "Menu special evenement avec reservation en ligne et promotion partage",
        "frequency": "4 a 5 publications par semaine",
        "kpi": ["Avis Google", "Reservations en ligne", "Partages Facebook"],
    },
    "tech": {
        "label": "Technologie & Digital",
        "audience": "Professionnels et entrepreneurs 25-45 ans, orientes performance",
        "platforms": ["LinkedIn", "Twitter/X", "YouTube"],
        "tone": "Expert, clair et oriente solutions",
        "strengths": ["Cible B2B avec fort pouvoir d'achat", "Autorité construite par contenu", "Scalabilite elevee"],
        "weaknesses": ["Cycle de vente long", "Necessite credibilite etablie", "Vocabulaire technique a vulgariser"],
        "content_ideas": ["Etudes de cas", "Tutoriels produit", "Webinaires", "Articles de fond LinkedIn"],
        "campaign": "Demo gratuite + case study client + testimonial video",
        "frequency": "3 a 4 publications par semaine",
        "kpi": ["Leads generes", "Taux d'ouverture email", "Vues LinkedIn"],
    },
    "sante": {
        "label": "Sante & Bien-etre",
        "audience": "Adultes 28-55 ans, preoccupes par leur sante et qualite de vie",
        "platforms": ["Instagram", "Facebook", "YouTube"],
        "tone": "Bienveillant, rassurant et scientifiquement credible",
        "strengths": ["Besoin fondamental et croissant", "Fort engagement autour du bien-etre", "Confiance = fidelite"],
        "weaknesses": ["Reglementation stricte", "Risque de desinformation", "Difficile differentiation"],
        "content_ideas": ["Conseils pratiques courts", "Interviews d'experts", "Temoignages transformation", "Routines bien-etre"],
        "campaign": "Challenge 21 jours avec hashtag dedie et suivi communautaire",
        "frequency": "4 a 5 publications par semaine",
        "kpi": ["Partages de conseils", "Inscriptions challenge", "Abonnes newsletter"],
    },
    "education": {
        "label": "Formation & Education",
        "audience": "Etudiants et professionnels 20-45 ans en quete de montee en competences",
        "platforms": ["LinkedIn", "YouTube", "Instagram"],
        "tone": "Pedagogique, motivant et accessible",
        "strengths": ["Demande croissante de formation", "Monetisation variee", "Communaute fidele"],
        "weaknesses": ["Marche tres concurrentiel", "Necessite autorite etablie", "Retention elevee exigee"],
        "content_ideas": ["Mini-lecons en video", "Chiffres cles du secteur", "Parcours apprenants", "Q&A en direct"],
        "campaign": "Acces gratuit a un module + upsell vers formation complete",
        "frequency": "3 a 5 publications par semaine",
        "kpi": ["Inscriptions cours", "Taux de completion", "Recommandations"],
    },
    "immobilier": {
        "label": "Immobilier",
        "audience": "Acquéreurs et investisseurs 30-55 ans avec capacite financiere",
        "platforms": ["Facebook", "Instagram", "LinkedIn"],
        "tone": "Professionnel, rassurant et transparent",
        "strengths": ["Transactions a haute valeur", "Differentiation par expertise locale", "Cycle long = relation forte"],
        "weaknesses": ["Cycle de vente tres long", "Dependance au marche", "Confiance difficile a etablir en ligne"],
        "content_ideas": ["Visites virtuelles", "Conseils acquisition", "Portraits de quartiers", "Temoignages acheteurs"],
        "campaign": "Serie 'Invest Smart' avec etudes de marche gratuites en echange d'un lead",
        "frequency": "3 a 4 publications par semaine",
        "kpi": ["Leads qualifies", "Demandes de visite", "Engagement Facebook"],
    },
    "commerce": {
        "label": "Commerce General",
        "audience": "Consommateurs 20-55 ans, diverse selon le produit",
        "platforms": ["Facebook", "Instagram", "WhatsApp Business"],
        "tone": "Direct, fiable et orienté valeur",
        "strengths": ["Large audience potentielle", "Flexibilite du catalogue", "Presence locale forte"],
        "weaknesses": ["Positionnement flou si non specifique", "Pression prix elevee", "Visibilite difficile"],
        "content_ideas": ["Mise en avant produits phares", "Promotions flash", "Deballages (unboxing)", "Avis clients"],
        "campaign": "Vente flash 48h avec compte a rebours et exclusivite abonnes",
        "frequency": "4 a 6 publications par semaine",
        "kpi": ["Conversions directes", "Clics WhatsApp", "Taux de retour clients"],
    },
}

# ─── Helper functions ──────────────────────────────────────────────────────────

def detect_sector(brand_name: str) -> str:
    name_lower = brand_name.lower()
    for sector, keywords in SECTOR_KEYWORDS.items():
        for kw in keywords:
            if kw in name_lower:
                return sector
    return "commerce"

def simulate_social_metrics(brand_name: str) -> dict:
    seed = sum(ord(c) for c in brand_name)
    random.seed(seed)
    return {
        "instagram": {
            "followers": random.randint(800, 12000),
            "engagement_rate": round(random.uniform(1.2, 6.8), 1),
            "posts_per_week": random.randint(1, 5),
            "score": random.randint(30, 85),
        },
        "tiktok": {
            "followers": random.randint(200, 8000),
            "avg_views": random.randint(500, 20000),
            "virality_potential": random.choice(["Moyen", "Bon", "Eleve"]),
            "score": random.randint(20, 75),
        },
        "facebook": {
            "followers": random.randint(500, 15000),
            "reach_weekly": random.randint(1000, 30000),
            "ad_potential": random.choice(["Modere", "Fort", "Tres fort"]),
            "score": random.randint(25, 80),
        },
    }

def compute_brand_score(metrics: dict) -> int:
    avg = (metrics["instagram"]["score"] + metrics["tiktok"]["score"] + metrics["facebook"]["score"]) // 3
    return avg

def build_response(brand_name: str, user_request: str) -> dict:
    sector_key = detect_sector(brand_name)
    profile = SECTOR_PROFILES[sector_key]
    metrics = simulate_social_metrics(brand_name)
    brand_score = compute_brand_score(metrics)

    return {
        "brand_name": brand_name,
        "sector": profile["label"],
        "brand_score": brand_score,
        "social_metrics": metrics,
        "analysis": {
            "audience": profile["audience"],
            "tone": profile["tone"],
            "strengths": profile["strengths"],
            "weaknesses": profile["weaknesses"],
        },
        "communication_strategy": {
            "priority_platforms": profile["platforms"],
            "frequency": profile["frequency"],
            "content_pillars": ["Notoriete", "Engagement", "Conversion", "Fidelisation"],
        },
        "content_ideas": profile["content_ideas"],
        "marketing_strategy": {
            "acquisition": f"Publicites ciblees sur {profile['platforms'][0]} + partenariat micro-influenceurs du secteur {profile['label']}",
            "retention": "Programme de fidelite via newsletter + offres exclusives abonnes",
            "upsell": "Recommendation de produits complementaires apres achat",
        },
        "campaign": {
            "title": f"Campagne de lancement — {brand_name}",
            "description": profile["campaign"],
            "kpi": profile.get("kpi", ["Engagement", "Conversions", "Portee"]),
        },
        "user_request_response": generate_request_insight(user_request, profile, brand_name),
    }

def generate_request_insight(request_text: str, profile: dict, brand_name: str) -> str:
    req_lower = request_text.lower()

    if any(w in req_lower for w in ["visibilite", "visible", "connu", "audience", "portee"]):
        return (
            f"Pour accroitre la visibilite de {brand_name}, la priorite est d'occuper {profile['platforms'][0]} "
            f"avec une frequence de {profile['frequency']}, en adoptant un ton {profile['tone'].lower()}. "
            f"Combinez cela avec des collaborations micro-influenceurs et des contenus formats courts (Reels, TikTok)."
        )
    elif any(w in req_lower for w in ["vente", "client", "convertir", "achat", "revenue", "chiffre"]):
        return (
            f"Pour augmenter les ventes de {brand_name}, orientez votre strategie vers la conversion : "
            f"posts produits avec appel a l'action fort, promotions flash, et retargeting publicitaire sur {profile['platforms'][0]}. "
            f"Rendez l'achat simple et immediat — chaque publication doit avoir une destination claire."
        )
    elif any(w in req_lower for w in ["content", "contenu", "post", "publier", "idee"]):
        return (
            f"Pour {brand_name}, votre contenu doit reposer sur 4 piliers : notoriete, education, conversion et communaute. "
            f"Publiez {profile['frequency']} sur {', '.join(profile['platforms'][:2])}, "
            f"en alternant formats : tutoriels, temoignages, coulisses et mises en avant produits."
        )
    elif any(w in req_lower for w in ["branding", "image", "identite", "marque", "logo", "style"]):
        return (
            f"Le branding de {brand_name} doit refleter un ton {profile['tone'].lower()}. "
            f"Definissez une charte graphique coherente (2-3 couleurs, 1-2 polices), "
            f"appliquez-la systematiquement sur tous vos visuels. La coherence visuelle est le premier facteur de memorisation de marque."
        )
    else:
        return (
            f"Pour {brand_name} dans le secteur {profile['label']}, notre analyse recommande de centrer votre strategie "
            f"sur {profile['platforms'][0]} avec un ton {profile['tone'].lower()}. "
            f"Voici notre plan d'action complet ci-dessous."
        )

# ─── Route ─────────────────────────────────────────────────────────────────────

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json(force=True)
    brand_name = data.get("brand_name", "").strip()
    user_request = data.get("user_request", "").strip()

    if not brand_name:
        return jsonify({"error": "Le nom de la marque est requis."}), 400

    result = build_response(brand_name, user_request)
    return jsonify(result)

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "service": "Branda.IA Backend"})

import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
