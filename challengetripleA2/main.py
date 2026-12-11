
# ==========================================
# 1. IMPORTATION DES BIBLIOTHEQUES
# ==========================================

import psutil
import platform
import socket
import time
import os

from collections import Counter


# ==========================================
# 2. SECTION SYSTEME
# ==========================================

nom = platform.node()

systeme = platform.system()

uptime_secondes = time.time() - psutil.boot_time()

heures = int(uptime_secondes // 3600)

minutes = int((uptime_secondes % 3600) // 60)

uptime = f"{heures} h {minutes} min"

utilisateurs = len(psutil.users())


# ==========================================
# 3. SECTION CPU
# ==========================================

coeurs = psutil.cpu_count(logical=False)

coeurs_logiques = psutil.cpu_count(logical=True)

frequence = psutil.cpu_freq().current

cpu = psutil.cpu_percent(interval=1)


# ==========================================
# 4. SECTION MEMOIRE RAM
# ==========================================

memoire = psutil.virtual_memory()

ram_totale = round(memoire.total / (1024 ** 3), 2)

ram_utilisee = round(memoire.used / (1024 ** 3), 2)

ram_pourcentage = memoire.percent


# ==========================================
# 5. SECTION RESEAU
# ==========================================

connexion = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

try:
    connexion.connect(("192.0.2.1", 80))
    adresse_ip = connexion.getsockname()[0]

except OSError:
    adresse_ip = "Indisponible"

finally:
    connexion.close()


# ==========================================
# 6. SECTION PROCESSUS
# ==========================================

processus = []

for proc in psutil.process_iter(
    ["pid", "name", "memory_info"]
):

    try:
        info = proc.info

        processus.append({
            "nom": info["name"],
            "pid": info["pid"],
            "memoire": info["memory_info"].rss
        })

    except (
        psutil.NoSuchProcess,
        psutil.AccessDenied,
        psutil.ZombieProcess
    ):
        pass


top_3 = sorted(
    processus,
    key=lambda p: p["memoire"],
    reverse=True
)[:3]


html_processus = ""

for proc in top_3:

    memoire_mo = round(
        proc["memoire"] / (1024 ** 2), 2
    )

    html_processus += (
        f"<p>{proc['nom']} | "
        f"PID : {proc['pid']} | "
        f"RAM : {memoire_mo} Mo</p>"
    )


# ==========================================
# 7. SECTION FICHIERS
# ==========================================

dossier = "mon_dossier"

extensions = []

for racine, dossiers, fichiers in os.walk(dossier):

    for fichier in fichiers:

        extension = os.path.splitext(fichier)[1].lower()

        if extension:
            extensions.append(extension)


statistiques = Counter(extensions)

html_statistiques = ""

for extension, nombre in statistiques.items():

    html_statistiques += (
        f"<p>{extension} : {nombre} fichier(s)</p>"
    )


# ==========================================
# 8. OUVERTURE DU FICHIER HTML
# ==========================================

with open("index.html", "r", encoding="utf-8") as fichier:

    contenu = fichier.read()


# ==========================================
# 9. REMPLACEMENT DES VARIABLES
# ==========================================

remplacements = {

    "{nom}": nom,
    "{systeme}": systeme,
    "{uptime}": uptime,
    "{utilisateurs}": str(utilisateurs),

    "{coeurs}": str(coeurs),
    "{coeurs_logiques}": str(coeurs_logiques),
    "{frequence}": str(round(frequence, 2)),
    "{cpu}": str(cpu),

    "{ram_totale}": str(ram_totale),
    "{ram_utilisee}": str(ram_utilisee),
    "{ram_pourcentage}": str(ram_pourcentage),

    "{adresse_ip}": adresse_ip,

    "{top_3}": html_processus,

    "{statistiques}": html_statistiques
}


for variable, valeur in remplacements.items():

    contenu = contenu.replace(variable, valeur)


# ==========================================
# 10. CREATION DU FICHIER HTML FINAL
# ==========================================

with open("resultat.html", "w", encoding="utf-8") as fichier:

    fichier.write(contenu)


print("================================")
print("TABLEAU DE BORD GENERE")
print("================================")

print("Fichier créé : resultat.html")
