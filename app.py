import streamlit as st
import pandas as pd

# =========================================================
# CONFIG PAGE
# =========================================================
st.set_page_config(
    page_title="Diagnostic Réglementaire GE",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# INITIALISATION SESSION STATE
# =========================================================
if "auto_result" not in st.session_state:
    st.session_state.auto_result = None

if "groupe_final" not in st.session_state:
    st.session_state.groupe_final = None

if "mode_final" not in st.session_state:
    st.session_state.mode_final = None

if "justification_finale" not in st.session_state:
    st.session_state.justification_finale = ""

# =========================================================
# CSS
# =========================================================
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #f4f7fb 0%, #eaf1fb 100%);
    }

    .main-title {
        font-size: 34px;
        font-weight: 800;
        color: #0f2747;
        margin-bottom: 0.3rem;
    }

    .subtitle {
        font-size: 16px;
        color: #4b6280;
        margin-bottom: 1.5rem;
    }

    .info-box {
        background: linear-gradient(135deg, #eef4fb 0%, #f8fbff 100%);
        padding: 20px;
        border-radius: 16px;
        border: 1px solid #d4e1f2;
        margin-bottom: 20px;
        box-shadow: 0 4px 14px rgba(0,0,0,0.04);
    }

    .card {
        background: white;
        padding: 20px;
        border-radius: 16px;
        border: 1px solid #e4ebf5;
        box-shadow: 0 4px 14px rgba(0,0,0,0.06);
        margin-bottom: 18px;
    }

    .metric-card {
        background: white;
        border-radius: 16px;
        padding: 18px;
        text-align: center;
        border: 1px solid #e4ebf5;
        box-shadow: 0 4px 14px rgba(0,0,0,0.05);
    }

    .metric-label {
        font-size: 13px;
        color: #6b7b93;
        font-weight: 600;
        margin-bottom: 8px;
        text-transform: uppercase;
    }

    .metric-value {
        font-size: 26px;
        font-weight: 800;
        color: #0f2747;
    }

    .metric-sub {
        font-size: 13px;
        color: #70839c;
        margin-top: 4px;
    }

    .badge {
        display: inline-block;
        padding: 8px 14px;
        border-radius: 999px;
        font-weight: 700;
        font-size: 14px;
        margin-top: 6px;
        margin-bottom: 10px;
    }

    .badge-securite {
        background-color: #fff4db;
        color: #b26a00;
        border: 1px solid #f2cf75;
    }

    .badge-secours {
        background-color: #eaf4ff;
        color: #0d63b8;
        border: 1px solid #8ec2f5;
    }

    .badge-tempszero {
        background-color: #ffe9e9;
        color: #c62828;
        border: 1px solid #f2a4a4;
    }

    .badge-aucun {
        background-color: #f3f4f6;
        color: #4b5563;
        border: 1px solid #d1d5db;
    }

    .result-box-securite {
        background: linear-gradient(135deg, #fffaf0 0%, #fff4db 100%);
        border: 1px solid #f2cf75;
        border-left: 8px solid #e0a100;
        padding: 22px;
        border-radius: 18px;
        margin-top: 10px;
    }

    .result-box-secours {
        background: linear-gradient(135deg, #f4f9ff 0%, #eaf4ff 100%);
        border: 1px solid #8ec2f5;
        border-left: 8px solid #0d63b8;
        padding: 22px;
        border-radius: 18px;
        margin-top: 10px;
    }

    .result-box-tempszero {
        background: linear-gradient(135deg, #fff5f5 0%, #ffe9e9 100%);
        border: 1px solid #f2a4a4;
        border-left: 8px solid #d32f2f;
        padding: 22px;
        border-radius: 18px;
        margin-top: 10px;
    }

    .result-box-aucun {
        background: linear-gradient(135deg, #f9fafb 0%, #f3f4f6 100%);
        border: 1px solid #d1d5db;
        border-left: 8px solid #6b7280;
        padding: 22px;
        border-radius: 18px;
        margin-top: 10px;
    }

    .note-box {
        background-color: #fff8e6;
        border: 1px solid #f2d27a;
        color: #7a5a00;
        padding: 14px 16px;
        border-radius: 12px;
        margin-top: 14px;
    }

    .final-output {
        background: linear-gradient(135deg, #eef8f1 0%, #f8fffb 100%);
        border: 2px solid #78c69b;
        border-left: 10px solid #2e8b57;
        padding: 24px;
        border-radius: 18px;
        margin-top: 20px;
        margin-bottom: 20px;
    }
</style>
""", unsafe_allow_html=True)

# =========================================================
# TITRE
# =========================================================
st.markdown(
    '<div class="main-title">⚡ Interface d’aide au choix du Groupe Électrogène</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="subtitle">Première partie : choix du niveau de groupe électrogène — automatique ou manuel.</div>',
    unsafe_allow_html=True
)

# =========================================================
# BASE
# =========================================================
data = [
    ["U", "Santé (Hôpitaux)", 1, 4, "Sécurité", "Blocs opératoires, réanimation, monitoring, SSI, respirateurs, éclairage de sécurité."],
    ["J", "Âgées / Handicapés", 1, 4, "Sécurité", "SSI, SMSI, DAS, lits médicalisés, désenfumage, sonorisation d'évacuation."],
    ["O", "Hôtels / Pensions", 1, 4, "Sécurité", "Alarme incendie nocturne, balisage, désenfumage des escaliers."],
    ["Rh", "Internats", 1, 4, "Sécurité", "Protection du public endormi, alerte incendie, SSI, balisage de secours."],
    ["OA", "Hôtels d'altitude", 1, 5, "Sécurité", "Survie en cas d'isolement, chauffage, éclairage, détection incendie."],
    ["L", "Salles spectacles", 1, 2, "Sécurité", "Éclairage anti-panique, sonorisation évacuation, DAS, désenfumage."],
    ["P", "Salles de danse", 1, 3, "Sécurité", "Éclairage d’évacuation rapide, SSI, SMSI."],
    ["Y", "Musées", 1, 3, "Secours", "Conservation hygrométrique, anti-intrusion, caméras, détection incendie."],
    ["X", "Établissements sportifs", 1, 3, "Secours", "Filtration, chauffage des bassins, éclairage des terrains."],
    ["V", "Lieux de culte", 1, 5, "Aucun", "Pas d’exigence générale systématique."],
    ["M", "Centres Com.", 1, 2, "Secours", "Froid, encaissement, désenfumage, détection intrusion."],
    ["N", "Restaurants / Cafés", 1, 3, "Secours", "Chaîne du froid, éclairage, caisse."],
    ["W", "Banques / Bureaux", 1, 2, "Temps Zéro", "Serveurs, données essentielles, PCS, onduleurs."],
    ["S", "Bibliothèques", 1, 5, "Aucun/Secours", "Conservation archives rares ou systèmes anti-vol."],
    ["T", "Salles d'exposition", 1, 2, "Sécurité", "Éclairage des stands, SSI, protection contre le vol."],
    ["GA", "Gares", 1, 3, "Sécurité", "Désenfumage, escaliers mécaniques, signalétique, PCS."],
    ["PS", "Parkings couverts", 1, 5, "Sécurité", "Extraction fumées toxiques, détection CO/NOx, insufflation."],
    ["EF", "Établissements flottants", 1, 5, "Sécurité", "Pompes de cale, alarme, éclairage."],
    ["SG", "Structures gonflables", 1, 5, "Sécurité", "Ventilateurs de maintien de pression."],
    ["BM", "Bains maures", 1, 4, "Secours", "Extraction vapeur, éclairage de sécurité."],
    ["IGH", "Immeubles Grande Hauteur", 1, 5, "Sécurité (Redondé)", "Ascenseurs pompiers, surpresseurs incendie, SMSI."],
    ["MIL", "Défense / Radars", 1, 5, "Temps Zéro + Tactique", "Surveillance radar, transmissions, filtration NBC."],
    ["AER", "Aéroports", 1, 5, "Temps Zéro", "Balisage pistes, tour de contrôle."]
]

df = pd.DataFrame(
    data,
    columns=["Code_type", "Designation", "Cat_Min", "Cat_Max", "Type_Groupe", "Equipements"]
)

erp_types = {
    "U - Santé (Hôpitaux)": "U",
    "J - Âgées / Handicapés": "J",
    "O - Hôtels / Pensions": "O",
    "Rh - Internats": "Rh",
    "OA - Hôtels d'altitude": "OA",
    "L - Salles spectacles": "L",
    "P - Salles de danse": "P",
    "Y - Musées": "Y",
    "X - Établissements sportifs": "X",
    "V - Lieux de culte": "V",
    "M - Centres Com.": "M",
    "N - Restaurants / Cafés": "N",
    "W - Banques / Bureaux": "W",
    "S - Bibliothèques": "S",
    "T - Salles d'exposition": "T",
    "GA - Gares": "GA",
    "PS - Parkings couverts": "PS",
    "EF - Établissements flottants": "EF",
    "SG - Structures gonflables": "SG",
    "BM - Bains maures": "BM",
    "IGH - Immeubles Grande Hauteur": "IGH",
    "MIL - Défense / Radars": "MIL",
    "AER - Aéroports": "AER",
}

TYPES_SPECIAUX = {"IGH", "MIL", "AER"}

SEUILS = {
    "U": 100,
    "J": 100,
    "O": 100,
    "Rh": 100,
    "OA": 20,
    "L": 50,
    "P": 120,
    "Y": 200,
    "X": 200,
    "V": 300,
    "M": 200,
    "N": 200,
    "W": 200,
    "S": 200,
    "T": 200,
    "GA": 200,
    "PS": 300,
    "EF": 100,
    "SG": 50,
    "BM": 100,
}

# =========================================================
# FONCTIONS
# =========================================================
def get_badge_html(type_groupe):
    tg = str(type_groupe).lower()
    if "temps zéro" in tg or "temps zero" in tg:
        return f'<span class="badge badge-tempszero">⚡ {type_groupe}</span>'
    elif "sécurité" in tg or "securite" in tg:
        return f'<span class="badge badge-securite">🛡️ {type_groupe}</span>'
    elif "secours" in tg and "aucun" not in tg:
        return f'<span class="badge badge-secours">🔋 {type_groupe}</span>'
    elif "aucun" in tg:
        return f'<span class="badge badge-aucun">ℹ️ {type_groupe}</span>'
    else:
        return f'<span class="badge badge-aucun">ℹ️ {type_groupe}</span>'

def get_result_box_class(type_groupe):
    tg = str(type_groupe).lower()
    if "temps zéro" in tg or "temps zero" in tg:
        return "result-box-tempszero"
    elif "sécurité" in tg or "securite" in tg:
        return "result-box-securite"
    elif "secours" in tg and "aucun" not in tg:
        return "result-box-secours"
    else:
        return "result-box-aucun"

def expliquer_groupe(type_groupe):
    tg = str(type_groupe)

    if "Temps Zéro" in tg or "Temps Zero" in tg:
        return """
<b>Temps Zéro</b> : aucune coupure n’est admissible.<br>
Les charges critiques doivent rester alimentées instantanément.
"""
    elif "Sécurité" in tg or "Securite" in tg:
        return """
<b>Groupe de Sécurité</b> : il alimente les installations participant directement à la protection des personnes.<br>
Exemples : éclairage de sécurité, SSI, désenfumage, équipements de survie.
"""
    elif "Secours" in tg and "Aucun" not in tg:
        return """
<b>Groupe de Secours</b> : il permet la continuité d’exploitation pour les usages importants, sans exigence de maintien instantané.
"""
    elif "Aucun/Secours" in tg:
        return """
<b>Aucun / Secours</b> : la réglementation n’impose pas strictement un groupe, mais un groupe de secours
peut être retenu selon les besoins d’exploitation et la criticité des charges.
"""
    else:
        return """
<b>Aucune exigence explicite</b> : la réglementation ERP n’impose pas directement un type de groupe électrogène pour ce cas.
"""

def avantages_groupe(type_groupe):
    tg = str(type_groupe)

    if "Temps Zéro" in tg or "Temps Zero" in tg:
        return """
• Continuité de service sans interruption.<br>
• Protection des charges ultra-critiques.<br>
• Réduction du risque de perte de données.<br>
• Très forte fiabilité pour les systèmes sensibles.
"""
    elif "Sécurité" in tg or "Securite" in tg:
        return """
• Protection directe des personnes.<br>
• Maintien de l’éclairage de sécurité, du SSI et du désenfumage.<br>
• Réponse adaptée aux exigences réglementaires de sécurité.<br>
• Réduction des risques en cas d’urgence.
"""
    elif "Secours" in tg and "Aucun" not in tg:
        return """
• Continuité d’exploitation des usages importants.<br>
• Réduction des pertes liées à l’arrêt d’activité.<br>
• Adapté aux charges acceptant une courte coupure.<br>
• Bon compromis entre besoin fonctionnel et coût.
"""
    elif "Aucun" in tg:
        return """
• Choix libre selon le besoin fonctionnel du client.<br>
• Souplesse pour la suite de l’étude.
"""
    else:
        return """
• Avantages à définir selon l’analyse fonctionnelle.
"""

def determiner_categorie_erp(code, effectif_total):
    if code in TYPES_SPECIAUX:
        return None, "Pour ce type, la catégorie n’est pas utilisée dans cette version."

    seuil = SEUILS.get(code, 100)

    if effectif_total > 1500:
        return 1, "Effectif total > 1500."
    elif effectif_total > 700:
        return 2, "Effectif total entre 701 et 1500."
    elif effectif_total > 300:
        return 3, "Effectif total entre 301 et 700."
    elif effectif_total >= seuil:
        return 4, f"Effectif total ({effectif_total}) ≥ seuil ({seuil})."
    else:
        return 5, f"Effectif total ({effectif_total}) < seuil ({seuil})."

def chercher_diagnostic_auto(code, categorie):
    code = code.strip().upper()

    if code in TYPES_SPECIAUX:
        resultat = df[df["Code_type"].astype(str).str.strip().str.upper() == code]
        return resultat.iloc[0] if not resultat.empty else None

    resultat = df[
        (df["Code_type"].astype(str).str.strip().str.upper() == code) &
        (df["Cat_Min"] <= categorie) &
        (df["Cat_Max"] >= categorie)
    ]
    return resultat.iloc[0] if not resultat.empty else None

def construire_resultat_manuel(groupe_choisi):
    groupe_str = str(groupe_choisi).strip()
    groupe_lower = groupe_str.lower()

    if "temps zéro" in groupe_lower or "temps zero" in groupe_lower:
        equipements = "Charges ultra-critiques : serveurs, systèmes de contrôle, équipements ne tolérant aucune interruption."
    elif "sécurité" in groupe_lower or "securite" in groupe_lower:
        equipements = "Éclairage de sécurité, SSI, désenfumage, alarmes, équipements participant directement à la protection des personnes."
    elif "aucun" in groupe_lower and "secours" in groupe_lower:
        equipements = "Aucune exigence réglementaire stricte, mais certains usages peuvent justifier un groupe de secours selon les besoins du client."
    elif groupe_lower == "secours" or ("secours" in groupe_lower and "aucun" not in groupe_lower):
        equipements = "Charges importantes d’exploitation : froid, ventilation utile, éclairage fonctionnel, informatique non vitale."
    elif "aucun" in groupe_lower:
        equipements = "Aucune exigence réglementaire explicite. Le choix dépend des besoins fonctionnels du client et des contraintes d’exploitation."
    else:
        equipements = "Équipements à définir selon l’analyse fonctionnelle de l’installation."

    return {
        "Designation": "Choix retenu",
        "Type_Groupe": groupe_str,
        "Equipements": equipements
    }

def afficher_sortie_finale():
    if st.session_state.groupe_final is not None:
        resultat = construire_resultat_manuel(st.session_state.groupe_final)
        badge_html = get_badge_html(resultat["Type_Groupe"])
        explication = expliquer_groupe(resultat["Type_Groupe"])
        avantages = avantages_groupe(resultat["Type_Groupe"])

        st.markdown("## ✅ Sortie finale à utiliser dans la 2ème partie")

        st.markdown(f"""
        <div class="final-output">
            <h3>🔗 Donnée d’entrée pour le choix de l’inverseur</h3>
            <p><b>Mode de sélection :</b> {st.session_state.mode_final}</p>
            {badge_html}
            <p><b>Groupe électrogène retenu :</b> {resultat['Type_Groupe']}</p>
            <p><b>Équipements concernés :</b> {resultat['Equipements']}</p>
            <h4>Explication</h4>
            <p>{explication}</p>
            <h4>Avantages</h4>
            <p>{avantages}</p>
        </div>
        """, unsafe_allow_html=True)

        justification_affichee = (
            st.session_state.justification_finale
            if st.session_state.justification_finale
            else "Aucune justification saisie."
        )

        st.markdown(f"""
        <div class="card">
            <p><b>Justification retenue :</b> {justification_affichee}</p>
        </div>
        """, unsafe_allow_html=True)

        st.success(f"Variable finale retenue pour la suite : {st.session_state.groupe_final}")

# =========================================================
# INTRO
# =========================================================
st.markdown("""
<div class="info-box">
    <b>Objectif de cette première partie :</b>
    choisir le <b>niveau de groupe électrogène</b> selon deux modes :
    <ul>
        <li><b>Détermination automatique</b> : l’interface propose le groupe à partir du type ERP et, si nécessaire, de la catégorie.</li>
        <li><b>Choix manuel</b> : le client impose directement le niveau souhaité.</li>
    </ul>
    La sortie finale sera utilisée comme <b>entrée de la 2ème partie : choix de l’inverseur</b>.
</div>
""", unsafe_allow_html=True)

mode_choix = st.radio(
    "Mode de choix du groupe électrogène",
    ["Détermination automatique", "Choix manuel"],
    horizontal=True
)

# =========================================================
# MODE AUTOMATIQUE
# =========================================================
if mode_choix == "Détermination automatique":
    st.markdown("## 1️⃣ Détermination automatique du groupe")

    erp_choice = st.selectbox("Type d'établissement", list(erp_types.keys()))
    code = erp_types[erp_choice]
    is_special = code in TYPES_SPECIAUX

    if is_special:
        st.info("Pour ce type, le choix est basé directement sur le type. La catégorie n’est pas utilisée.")
        effectif_total = 0
    else:
        effectif_total = st.number_input("Effectif total admissible", min_value=0, step=1, value=0)

    if st.button("Lancer la détermination automatique", use_container_width=True):
        categorie, justification = determiner_categorie_erp(code, effectif_total)
        row = chercher_diagnostic_auto(code, categorie)

        st.session_state.auto_result = {
            "categorie": categorie,
            "justification": justification,
            "code": code,
            "erp_choice": erp_choice,
            "effectif_total": effectif_total if not is_special else "N/A",
            "row": row
        }
        st.session_state.groupe_final = None
        st.session_state.mode_final = None
        st.session_state.justification_finale = ""

    if st.session_state.auto_result is not None:
        result = st.session_state.auto_result
        row = result["row"]

        st.markdown("### Résultat de la détermination")

        c1, c2, c3 = st.columns(3)

        with c1:
            valeur_cat = "N/A" if result["categorie"] is None else result["categorie"]
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Catégorie ERP</div>
                <div class="metric-value">{valeur_cat}</div>
                <div class="metric-sub">Catégorie calculée</div>
            </div>
            """, unsafe_allow_html=True)

        with c2:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Code ERP</div>
                <div class="metric-value">{result["code"]}</div>
                <div class="metric-sub">{result["erp_choice"]}</div>
            </div>
            """, unsafe_allow_html=True)

        with c3:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Effectif total</div>
                <div class="metric-value">{result["effectif_total"]}</div>
                <div class="metric-sub">Public + personnel</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="card">
            <h3>📖 Justification réglementaire</h3>
            <p>{result["justification"]}</p>
        </div>
        """, unsafe_allow_html=True)

        if row is not None:
            type_grp = row["Type_Groupe"]
            badge_html = get_badge_html(type_grp)
            result_class = get_result_box_class(type_grp)
            explication = expliquer_groupe(type_grp)
            avantages = avantages_groupe(type_grp)

            st.markdown(f"""
            <div class="{result_class}">
                <h3>⚡ Groupe recommandé automatiquement</h3>
                {badge_html}
                <p><b>Désignation :</b> {row['Designation']}</p>
                <p><b>Type de groupe :</b> {type_grp}</p>
                <p><b>Équipements concernés :</b> {row['Equipements']}</p>
                <h4>Pourquoi ce groupe ?</h4>
                <p>{explication}</p>
                <h4>Avantages</h4>
                <p>{avantages}</p>
            </div>
            """, unsafe_allow_html=True)

            type_grp_lower = str(type_grp).lower()

            if "aucun" in type_grp_lower and "secours" in type_grp_lower:
                st.markdown("""
                <div class="card">
                    <h3>📝 Choix complémentaire demandé</h3>
                    <p>
                    Ce cas correspond à une situation intermédiaire :
                    la réglementation ERP ne rend pas le groupe strictement obligatoire,
                    mais un <b>groupe de secours</b> peut être retenu selon les besoins d’exploitation.
                    </p>
                    <p>Veuillez choisir la décision finale à transmettre à la 2ème partie.</p>
                </div>
                """, unsafe_allow_html=True)

                choix_aucun_secours = st.radio(
                    "Décision finale pour ce cas",
                    ["Aucun", "Secours"],
                    horizontal=True,
                    key="choix_aucun_secours"
                )

                justification_aucun_secours = st.text_area(
                    "Justification du choix retenu (optionnel)",
                    key="justification_aucun_secours",
                    placeholder="Exemple : absence de charges critiques, donc aucun groupe retenu. Ou bien continuité d’exploitation souhaitée, donc groupe secours."
                )

                apercu = construire_resultat_manuel(choix_aucun_secours)
                badge_apercu = get_badge_html(apercu["Type_Groupe"])
                class_apercu = get_result_box_class(apercu["Type_Groupe"])
                exp_apercu = expliquer_groupe(apercu["Type_Groupe"])
                adv_apercu = avantages_groupe(apercu["Type_Groupe"])

                st.markdown(f"""
                <div class="{class_apercu}">
                    <h3>⚡ Choix final proposé</h3>
                    {badge_apercu}
                    <p><b>Type de groupe sélectionné :</b> {apercu['Type_Groupe']}</p>
                    <p><b>Équipements concernés :</b> {apercu['Equipements']}</p>
                    <h4>Explication</h4>
                    <p>{exp_apercu}</p>
                    <h4>Avantages</h4>
                    <p>{adv_apercu}</p>
                </div>
                """, unsafe_allow_html=True)

                if st.button("Confirmer ce groupe pour la 2ème partie", key="confirm_aucun_secours"):
                    st.session_state.groupe_final = choix_aucun_secours
                    st.session_state.mode_final = "Choix client après cas réglementaire 'Aucun/Secours'"
                    st.session_state.justification_finale = justification_aucun_secours

            elif "aucun" in type_grp_lower and "secours" not in type_grp_lower:
                st.markdown("""
                <div class="card">
                    <h3>📝 Aucun groupe imposé</h3>
                    <p>
                    Pour ce cas, la réglementation ERP n’impose pas de groupe électrogène.
                    Vous pouvez néanmoins retenir un groupe si le client souhaite un niveau de continuité particulier.
                    </p>
                </div>
                """, unsafe_allow_html=True)

                choix_apres_aucun = st.selectbox(
                    "Choisir la décision finale",
                    ["Aucun", "Secours", "Sécurité", "Temps Zéro"],
                    key="choix_apres_aucun"
                )

                justification_apres_aucun = st.text_area(
                    "Justification du choix retenu (optionnel)",
                    key="justification_apres_aucun",
                    placeholder="Exemple : aucun groupe imposé réglementairement, mais secours souhaité pour assurer la continuité d’exploitation."
                )

                apercu = construire_resultat_manuel(choix_apres_aucun)
                badge_apercu = get_badge_html(apercu["Type_Groupe"])
                class_apercu = get_result_box_class(apercu["Type_Groupe"])
                exp_apercu = expliquer_groupe(apercu["Type_Groupe"])
                adv_apercu = avantages_groupe(apercu["Type_Groupe"])

                st.markdown(f"""
                <div class="{class_apercu}">
                    <h3>⚡ Choix final proposé</h3>
                    {badge_apercu}
                    <p><b>Type de groupe sélectionné :</b> {apercu['Type_Groupe']}</p>
                    <p><b>Équipements concernés :</b> {apercu['Equipements']}</p>
                    <h4>Explication</h4>
                    <p>{exp_apercu}</p>
                    <h4>Avantages</h4>
                    <p>{adv_apercu}</p>
                </div>
                """, unsafe_allow_html=True)

                if st.button("Confirmer ce groupe pour la 2ème partie", key="confirm_after_aucun"):
                    st.session_state.groupe_final = choix_apres_aucun
                    st.session_state.mode_final = "Choix client après absence d’exigence réglementaire"
                    st.session_state.justification_finale = justification_apres_aucun

            else:
                if st.button("Confirmer ce groupe pour la 2ème partie", key="confirm_auto"):
                    st.session_state.groupe_final = type_grp
                    st.session_state.mode_final = "Détermination automatique"
                    st.session_state.justification_finale = "Groupe retenu automatiquement selon la base ERP."

        else:
            st.markdown("""
            <div class="result-box-aucun">
                <h3>ℹ️ Résultat réglementaire</h3>
                <p>
                Pour ce cas, les normes et la réglementation ERP n’imposent pas explicitement
                un niveau précis de groupe électrogène dans la base actuelle.
                </p>
                <p>
                Le client peut donc choisir le groupe à retenir selon les contraintes fonctionnelles
                et d’exploitation.
                </p>
            </div>
            """, unsafe_allow_html=True)

            groupe_libre = st.selectbox(
                "Choisir le type de groupe à retenir",
                ["Aucun", "Secours", "Sécurité", "Temps Zéro"],
                key="groupe_libre_auto"
            )

            justification_libre = st.text_area(
                "Justification du choix retenu (optionnel)",
                key="justification_libre_auto",
                placeholder="Exemple : continuité d’exploitation souhaitée par le client."
            )

            apercu = construire_resultat_manuel(groupe_libre)
            badge_html = get_badge_html(apercu["Type_Groupe"])
            result_class = get_result_box_class(apercu["Type_Groupe"])
            explication = expliquer_groupe(apercu["Type_Groupe"])
            avantages = avantages_groupe(apercu["Type_Groupe"])

            st.markdown(f"""
            <div class="{result_class}">
                <h3>⚡ Groupe choisi par le client</h3>
                {badge_html}
                <p><b>Type de groupe sélectionné :</b> {apercu['Type_Groupe']}</p>
                <p><b>Équipements concernés :</b> {apercu['Equipements']}</p>
                <h4>Explication</h4>
                <p>{explication}</p>
                <h4>Avantages</h4>
                <p>{avantages}</p>
            </div>
            """, unsafe_allow_html=True)

            if st.button("Confirmer ce groupe pour la 2ème partie", key="confirm_manual_from_auto"):
                st.session_state.groupe_final = groupe_libre
                st.session_state.mode_final = "Choix client après analyse automatique"
                st.session_state.justification_finale = justification_libre

# =========================================================
# MODE MANUEL
# =========================================================
else:
    st.markdown("## 1️⃣ Choix manuel du groupe")

    groupe_manuel = st.selectbox(
        "Choisissez directement le niveau de groupe électrogène",
        ["Aucun", "Secours", "Sécurité", "Temps Zéro"]
    )

    justification_client = st.text_area(
        "Justification / remarque du client (optionnel)",
        placeholder="Exemple : le client souhaite imposer un niveau Temps Zéro pour des raisons d’exploitation critique."
    )

    apercu = construire_resultat_manuel(groupe_manuel)
    badge_html = get_badge_html(apercu["Type_Groupe"])
    result_class = get_result_box_class(apercu["Type_Groupe"])
    explication = expliquer_groupe(apercu["Type_Groupe"])
    avantages = avantages_groupe(apercu["Type_Groupe"])

    st.markdown(f"""
    <div class="{result_class}">
        <h3>⚡ Aperçu du groupe choisi</h3>
        {badge_html}
        <p><b>Type de groupe :</b> {apercu['Type_Groupe']}</p>
        <p><b>Équipements concernés :</b> {apercu['Equipements']}</p>
        <h4>Explication</h4>
        <p>{explication}</p>
        <h4>Avantages</h4>
        <p>{avantages}</p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("Confirmer ce groupe pour la 2ème partie", key="confirm_manual_direct"):
        st.session_state.groupe_final = groupe_manuel
        st.session_state.mode_final = "Choix manuel direct"
        st.session_state.justification_finale = justification_client

# =========================================================
# SORTIE FINALE
# =========================================================
afficher_sortie_finale()

# =========================================================
# NOTE
# =========================================================
st.markdown("""
<div class="note-box">
    <b>Remarque :</b> la sortie finale ci-dessus est la <b>valeur à transmettre à la 2ème partie</b> :
    le <b>choix de l’inverseur</b>.
</div>
""", unsafe_allow_html=True)

with st.expander("📂 Voir la base utilisée"):
    st.dataframe(df, use_container_width=True)