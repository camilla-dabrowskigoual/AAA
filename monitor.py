# On importe les bibliothèques

import psutil # Permet de récupérer les informations sur les ressources et l'activité du système (CPU, RAM...)
import platform # Permet de récupérer les informations d'identification du système
import datetime # Permet de manipuler des dates et des heures
import socket # Permet de récupérer certaines informations réseau
import os # Permet d'interagir avec les dossiers et les fichiers
import pathlib # Permet de manipuler les chemins des dossiers et fichiers


# Informations sur le processeur

# Nombre de coeurs du processeur CPU

number_hearts_CPU = psutil.cpu_count(logical=False)
# On écrit logical=False pour avoir uniquement le nombre de coeurs physiques et pas les processeurs logiques

print("Le nombre de coeurs physiques du processeur CPU est de ", number_hearts_CPU)


# Fréquence actuelle du CPU

frequence_CPU = round(psutil.cpu_freq().current, 2)
# On met .current pour avoir la fréquence actuelle du CPU
# round() permet d'arrondir le résultat à 2 chiffres après la virgule   

print("La fréquence actuelle du CPU est de ", frequence_CPU, "MHz")


# Pourcentage d'utilisation du CPU
# Permet de savoir si le CPU est plus ou moins occupé à réaliser des tâches

utilization_CPU = round(psutil.cpu_percent(interval=2), 2)
# On met interval=2, c'est-à-dire qu'on mesure l'activité du CPU pendant 2s

print("Le pourcentage d'utilisation du CPU est de ", utilization_CPU, "%")




# Informations sur la mémoire

# RAM utilisée (en octets)

used_RAM_octet = psutil.virtual_memory().used

print("La RAM utilisée en octets est de ", used_RAM_octet, "octets")


# RAM utilisée (en GB)

used_RAM_GB = round(used_RAM_octet/10**9, 2)

print("La RAM utilisée en GB est de ", used_RAM_GB, "GB")


# RAM totale (en octets)

all_RAM_octet = psutil.virtual_memory().total

print("La RAM totale en octets est de ", all_RAM_octet, "octets")


# RAM totale (en GB)

all_RAM_GB = round(all_RAM_octet/10**9, 2)

print("La RAM totale en GB est de ", all_RAM_GB, "GB")


# Pourcentage d'utilisation de la RAM

utilization_RAM = round(psutil.virtual_memory().percent, 2)

print("Le pourcentage d'utilisation de la RAM est de ", utilization_RAM, "%")




# Informations système générales

# Nom de la machine

name = platform.node()

print("Le nom de la machine est : ", name)


# Système d'exploitation

system = platform.system()

print("Le système d'exploitation est : ", system)


# Système d'exploitation (distribution)

distribution = platform.freedesktop_os_release()["NAME"]

print("La distribution du système d'exploitation est : ", distribution)


# Système d'exploitation (version)

version = platform.freedesktop_os_release()["VERSION"]

print("La version du système d'exploitation est : ", version)


# Heure de démarrage du système

boot_time = psutil.boot_time()
# On obtient le nombre de secondes écoulées entre le 01/01/1970 à 00h00 UTC et la date et l'heure exacte de démarrage du système

boot_date = datetime.datetime.fromtimestamp(boot_time)
# On convertit ce temps écoulé en une date et une heure

boot_hour = boot_date.time().replace(microsecond=0)
# On extrait seulement l'heure avec .time()
# replace(microsecond=0) permet de supprimer les microsecondes

print("L'heure de démarrage du système est : ", boot_hour)


# Temps écoulé depuis le démarrage (uptime)

current_date = datetime.datetime.now()

uptime = current_date - boot_date

# On conserve uniquement les secondes entières
uptime = datetime.timedelta(seconds=int(uptime.total_seconds()))

# Avec total_seconds on met uptime tout en secondes
# Avec int() on prend juste la partie entière de notre resultat en secondes
# Avec timedelta transforme cette valeur en seconde en une durée sous la forme jours, heures:minutes:secondes.microsecondes

print("Le temps écoulé depuis le démarrage est de : ", uptime)


# Nombre d'utilisateurs connectés

users_name = psutil.users()
# Permet de récupérer la liste des sessions utilisateurs connectées

number_users_connected = len(users_name)

print("Le nombre d'utilisateurs connectés est : ", number_users_connected)


# Adresse IP principale

# Création d'un socket (permet de communiquer sur un réseau)
# AF_INET permet d'indiquer que nous voulons utiliser des adresses IP de type IPv4
# SOCK_DGRAM permet d'utiliser le protocole UDP sans établir de connexion réelle avec le destinataire

connection = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

connection.connect(("8.8.8.8", 80))
# On indique une destination à notre socket : serveur de Google, adresse IP 8.8.8.8, port 80

main_adress_IP = connection.getsockname()[0]
# On récupère notre adresse IP qui est le premier élément [0] du tuple que nous renvoie getsockname()

connection.close()
# On ferme le socket

print("L'adresse IP principale est : ", main_adress_IP)




# Informations sur les processus

# Liste des processus en cours avec leur consommation CPU (%)

for i in psutil.process_iter():
    try:
        print("La consommation CPU du processus ", i.name(), "est de ", round(i.cpu_percent(interval=0.1), 2), "%")
    except (psutil.NoSuchProcess, psutil.AccessDenied):
        continue

# Pour chaque processus, on essaie d'afficher ses informations sauf si processus introuvable ou pas d'accès dans ce cas on continue avec l'autre processus


# Liste des processus en cours avec leur consommation RAM (%)

for i in psutil.process_iter():
    try:
        print("La consommation RAM du processus ", i.name(), "est de ", round(i.memory_percent(), 2), "%")
    except (psutil.NoSuchProcess, psutil.AccessDenied):
        continue




# Top 3 des processus les plus gourmands en ressources

# Top 3 des processus qui ont leur consommation CPU la plus élevée (%)

list_CPU = []

for i in psutil.process_iter():
    try:
        list_CPU.append((i.cpu_percent(interval=0.1), i.name()))
    except (psutil.NoSuchProcess, psutil.AccessDenied):
        continue

list_CPU.sort(reverse=True)

list_top3_CPU = list_CPU[:3]

print("Le top 3 des processus qui ont leur consommation CPU la plus élevée est : ")

for j in list_top3_CPU:
    print(j[1], ":", round(j[0], 2), "%")


# Top 3 des processus qui ont leur consommation RAM la plus élevée (%)

list_RAM = []

for i in psutil.process_iter():
    try:
        list_RAM.append((i.memory_percent(), i.name()))
    except (psutil.NoSuchProcess, psutil.AccessDenied):
        continue

list_RAM.sort(reverse=True)

list_top3_RAM = list_RAM[:3]

print("Le top 3 des processus qui ont leur consommation RAM la plus élevée est : ")

for j in list_top3_RAM:
    print(j[1], ":", round(j[0], 2), "%")




# Analyse de fichiers

# Analyser un dossier au choix (par exemple /home/votre_utilisateur ou Documents)

folder = "/home/monitoring/Documents"

elements = os.scandir(folder)

for i in elements:
    if i.is_file():
        print(i.name)


# Comptage du nombre de fichiers total et pour chaque extension : .txt, .py, .pdf, .jpg

folder = "/home/monitoring/Documents"

elements = os.scandir(folder)

count_txt = 0
count_py = 0
count_pdf = 0
count_jpg = 0
count_total = 0

for i in elements:
    if i.is_file():
        count_total = count_total + 1

        if i.name.endswith(".txt"):
            count_txt = count_txt + 1
        elif i.name.endswith(".py"):
            count_py = count_py + 1
        elif i.name.endswith(".pdf"):
            count_pdf = count_pdf + 1
        elif i.name.endswith(".jpg"):
            count_jpg = count_jpg + 1

print("Le nombre de fichiers pour ces 4 extensions précises : .txt, .py, .pdf, .jpg est : ")

print("Pour .txt : ", count_txt, "fichiers")
print("Pour .py : ", count_py, "fichiers")
print("Pour .pdf : ", count_pdf, "fichiers")
print("Pour .jpg : ", count_jpg, "fichiers")

print("Le nombre de fichiers total est : ", count_total)


# Calculer le pourcentage que représente chaque type de fichier par rapport au total

if count_total > 0:

    percent_txt = round((count_txt/count_total)*100, 2)
    percent_py = round((count_py/count_total)*100, 2)
    percent_pdf = round((count_pdf/count_total)*100, 2)
    percent_jpg = round((count_jpg/count_total)*100, 2)

    print("Le pourcentage que représente les fichiers de type .txt par rapport au total est de : ", percent_txt, "%")
    print("Le pourcentage que représente les fichiers de type .py par rapport au total est de : ", percent_py, "%")
    print("Le pourcentage que représente les fichiers de type .pdf par rapport au total est de : ", percent_pdf, "%")
    print("Le pourcentage que représente les fichiers de type .jpg par rapport au total est de : ", percent_jpg, "%")

else:

    percent_txt = 0
    percent_py = 0
    percent_pdf = 0
    percent_jpg = 0

    print("Le dossier ne contient aucun fichier")


# On sauvegarde les compteurs avant les bonus
# Cela permet de conserver les résultats de l'analyse non récursive pour le HTML

basic_count_txt = count_txt
basic_count_py = count_py
basic_count_pdf = count_pdf
basic_count_jpg = count_jpg




# POUR ALLER PLUS LOIN




# Analyse système avancée

# Charge système moyenne (load average load1, load5, load15)

# Charge moyenne = nombre moyen de tâches en cours d'exécution ou en attente de certaines ressources

load_average = psutil.getloadavg()
# La fonction getloadavg() renvoie un tuple de 3 valeurs (load1, load5, load15)

load1 = round(load_average[0], 2)
load5 = round(load_average[1], 2)
load15 = round(load_average[2], 2)

print("La charge système moyenne sur la dernière minute load1 est de : ", load1)
print("La charge système moyenne sur les 5 dernières minutes load5 est de : ", load5)
print("La charge système moyenne sur les 15 dernières minutes load15 est de : ", load15)




# Nombre de coeurs, % utilisés de chaque coeur/thread

# Nombre de coeurs physiques et logiques

physical_cores = psutil.cpu_count(logical=False)
# Nombre de coeurs physiques

logical_cores = psutil.cpu_count(logical=True)
# Nombre de coeurs logiques

print("Le nombre de coeurs physiques est : ", physical_cores)
print("Le nombre de coeurs logiques est : ", logical_cores)


# Pourcentage d'utilisation de chaque coeur logique (thread)

percent_logical_core = psutil.cpu_percent(interval=2, percpu=True)

print("Pourcentage d'utilisation des coeurs logiques", percent_logical_core)




# Analyse système approfondie

# Parcourir récursivement tous les sous-dossiers du répertoire choisi

folder = pathlib.Path("/home/monitoring/Documents")
# Path permet de transformer le chemin du dossier qui est une chaîne de caractères en un objet manipulable

subfolders = list(folder.rglob("*/"))

# .rglob("*/") parcourt récursivement (r) tous les sous-dossiers de folder
# list() car sinon on a juste un générateur engendré par rglob()

print("Les sous-dossiers du répertoire choisi sont : ", subfolders)




# Analyser plus d'extensions de fichiers (10+)

folder = pathlib.Path("/home/monitoring/Documents")

elements = folder.rglob("*")
# On analyse en profondeur folder de manière récursive avec rglob()
# On récupère tous les fichiers et dossiers avec "*"

count_jpg = 0
count_pdf = 0
count_py = 0
count_txt = 0
count_js = 0
count_mp3 = 0
count_mp4 = 0
count_docx = 0
count_html = 0
count_css = 0
count_png = 0
count_xlsx = 0

for i in elements:
    if i.is_file():

        if i.name.endswith(".jpg"):
            count_jpg += 1

        if i.name.endswith(".pdf"):
            count_pdf += 1

        if i.name.endswith(".py"):
            count_py += 1

        if i.name.endswith(".txt"):
            count_txt += 1

        if i.name.endswith(".js"):
            count_js += 1

        if i.name.endswith(".mp3"):
            count_mp3 += 1

        if i.name.endswith(".mp4"):
            count_mp4 += 1

        if i.name.endswith(".docx"):
            count_docx += 1

        if i.name.endswith(".html"):
            count_html += 1

        if i.name.endswith(".css"):
            count_css += 1

        if i.name.endswith(".png"):
            count_png += 1

        if i.name.endswith(".xlsx"):
            count_xlsx += 1

print("Pour .jpg : ", count_jpg, "fichiers")
print("Pour .pdf : ", count_pdf, "fichiers")
print("Pour .py : ", count_py, "fichiers")
print("Pour .txt : ", count_txt, "fichiers")
print("Pour .js : ", count_js, "fichiers")
print("Pour .mp3 : ", count_mp3, "fichiers")
print("Pour .mp4 : ", count_mp4, "fichiers")
print("Pour .docx : ", count_docx, "fichiers")
print("Pour .html : ", count_html, "fichiers")
print("Pour .css : ", count_css, "fichiers")
print("Pour .png : ", count_png, "fichiers")
print("Pour .xlsx : ", count_xlsx, "fichiers")




# Calculer la taille totale des fichiers par type de fichier

folder = pathlib.Path("/home/monitoring/Documents")

elements = folder.rglob("*")

size_jpg = 0
size_pdf = 0
size_py = 0
size_txt = 0
size_js = 0
size_mp3 = 0
size_mp4 = 0
size_docx = 0
size_html = 0
size_css = 0
size_png = 0
size_xlsx = 0

for i in elements:
    if i.is_file():

        if i.name.endswith(".jpg"):
            size_jpg = size_jpg + i.stat().st_size

            # stat() fait partie de pathlib.Path et permet d'obtenir des infos sur un fichier
            # st_size permet de connaître la taille du fichier en octets

        if i.name.endswith(".pdf"):
            size_pdf = size_pdf + i.stat().st_size

        if i.name.endswith(".py"):
            size_py = size_py + i.stat().st_size

        if i.name.endswith(".txt"):
            size_txt = size_txt + i.stat().st_size

        if i.name.endswith(".js"):
            size_js = size_js + i.stat().st_size

        if i.name.endswith(".mp3"):
            size_mp3 = size_mp3 + i.stat().st_size

        if i.name.endswith(".mp4"):
            size_mp4 = size_mp4 + i.stat().st_size

        if i.name.endswith(".docx"):
            size_docx = size_docx + i.stat().st_size

        if i.name.endswith(".html"):
            size_html = size_html + i.stat().st_size

        if i.name.endswith(".css"):
            size_css = size_css + i.stat().st_size

        if i.name.endswith(".png"):
            size_png = size_png + i.stat().st_size

        if i.name.endswith(".xlsx"):
            size_xlsx = size_xlsx + i.stat().st_size

# On conserve les tailles en octets pour éviter les nombres en notation scientifique

print("La taille totale des fichiers de type .jpg est de : ", size_jpg, "octets")
print("La taille totale des fichiers de type .pdf est de : ", size_pdf, "octets")
print("La taille totale des fichiers de type .py est de : ", size_py, "octets")
print("La taille totale des fichiers de type .txt est de : ", size_txt, "octets")
print("La taille totale des fichiers de type .js est de : ", size_js, "octets")
print("La taille totale des fichiers de type .mp3 est de : ", size_mp3, "octets")
print("La taille totale des fichiers de type .mp4 est de : ", size_mp4, "octets")
print("La taille totale des fichiers de type .docx est de : ", size_docx, "octets")
print("La taille totale des fichiers de type .html est de : ", size_html, "octets")
print("La taille totale des fichiers de type .css est de : ", size_css, "octets")
print("La taille totale des fichiers de type .png est de : ", size_png, "octets")
print("La taille totale des fichiers de type .xlsx est de : ", size_xlsx, "octets")




# Identifier les fichiers les plus volumineux

folder = pathlib.Path("/home/monitoring/Documents")

elements = folder.rglob("*")

list_size = []

for i in elements:
    if i.is_file():
        list_size.append((i.stat().st_size, str(i)))
        # str(i) permet d'indiquer le chemin de chaque fichier

list_size.sort(reverse=True)
# On trie la liste dans l'ordre décroissant de la plus grande taille à la plus petite taille

top3_list_size = list_size[:3]

print("Le top 3 des fichiers les plus volumineux est : ")

for j in top3_list_size:
    print(j[1], ":", j[0], "octets")




# GENERATION DU RAPPORT HTML


# Lecture du fichier HTML

with open("template.html", "r", encoding="utf-8") as file:
    html = file.read()

# open() permet d'ouvrir le fichier template.html
# "r" signifie read (lecture)
# encoding="utf-8" permet de lire correctement les accents
# file.read() permet de récupérer tout le contenu du fichier
# On stocke le contenu du fichier dans la variable html




# Remplacement des variables du système

# replace() permet de remplacer les variables entre doubles accolades
# par les informations récupérées avec Python
# str() permet de convertir les nombres et les autres valeurs en chaînes de caractères

html = html.replace("{{ machine_name }}", name)

html = html.replace("{{ operating_system }}", distribution + " " + version)

html = html.replace("{{ uptime }}", str(uptime)) # On met str() car dans replace il faut seulement des chaînes de caractères

html = html.replace("{{ connected_users }}", str(number_users_connected))




# Remplacement des variables du CPU

html = html.replace("{{ cpu_cores }}", str(number_hearts_CPU))

html = html.replace("{{ cpu_frequency }}", str(frequence_CPU))

html = html.replace("{{ cpu_usage }}", str(utilization_CPU))




# Remplacement des variables de la RAM

html = html.replace("{{ total_ram }}", str(all_RAM_GB))

html = html.replace("{{ used_ram }}", str(used_RAM_GB))

html = html.replace("{{ ram_usage }}", str(utilization_RAM))




# Remplacement de l'adresse IP

html = html.replace("{{ main_ip_address }}", main_adress_IP)




# Date et heure de génération

timestamp = datetime.datetime.now().strftime("%d/%m/%Y à %H:%M:%S")

# strftime() permet de choisir le format d'affichage de la date et de l'heure
# %d = jour
# %m = mois
# %Y = année
# %H = heures
# %M = minutes
# %S = secondes

html = html.replace("{{ timestamp }}", timestamp)




# Remplacement des processus CPU

# Le premier indice correspond à la position du processus dans la liste
# Le deuxième indice correspond à la position de l'information dans le tuple
# [0] correspond au pourcentage
# [1] correspond au nom du processus

html = html.replace("{{ cpu_process_1 }}", list_top3_CPU[0][1])
html = html.replace("{{ cpu_usage_1 }}", str(round(list_top3_CPU[0][0], 2)))

html = html.replace("{{ cpu_process_2 }}", list_top3_CPU[1][1])
html = html.replace("{{ cpu_usage_2 }}", str(round(list_top3_CPU[1][0], 2)))

html = html.replace("{{ cpu_process_3 }}", list_top3_CPU[2][1])
html = html.replace("{{ cpu_usage_3 }}", str(round(list_top3_CPU[2][0], 2)))




# Remplacement des processus RAM

html = html.replace("{{ ram_process_1 }}", list_top3_RAM[0][1])
html = html.replace("{{ ram_usage_1 }}", str(round(list_top3_RAM[0][0], 2)))

html = html.replace("{{ ram_process_2 }}", list_top3_RAM[1][1])
html = html.replace("{{ ram_usage_2 }}", str(round(list_top3_RAM[1][0], 2)))

html = html.replace("{{ ram_process_3 }}", list_top3_RAM[2][1])
html = html.replace("{{ ram_usage_3 }}", str(round(list_top3_RAM[2][0], 2)))




# Remplacement des statistiques des fichiers

html = html.replace("{{ total_files }}", str(count_total))

html = html.replace("{{ txt_count }}", str(basic_count_txt))
html = html.replace("{{ txt_percent }}", str(percent_txt))

html = html.replace("{{ py_count }}", str(basic_count_py))
html = html.replace("{{ py_percent }}", str(percent_py))

html = html.replace("{{ pdf_count }}", str(basic_count_pdf))
html = html.replace("{{ pdf_percent }}", str(percent_pdf))

html = html.replace("{{ jpg_count }}", str(basic_count_jpg))
html = html.replace("{{ jpg_percent }}", str(percent_jpg))




# Création du fichier index.html

with open("index.html", "w", encoding="utf-8") as file:
    file.write(html)

# "w" signifie write (écriture)
# Si index.html n'existe pas, Python le crée
# Si index.html existe déjà, Python remplace son contenu
# file.write(html) permet d'écrire le contenu HTML avec toutes les données récupérées

print("Le rapport index.html a été généré.")