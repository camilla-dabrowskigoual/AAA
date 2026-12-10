#On importe la bibliothèque psutil
import psutil

#Informations sur le processeur
    
#Nombre de coeurs du processeur CPU
number_hearts_CPU = psutil.cpu_count(logical=False) #On écrit logical=False pour avoir uniquement le nombre de coeurs physiques et pas les processeurs logiques
print("Le nombre de coeurs physiques du processeur CPU est de ", number_hearts_CPU)

#Fréquence actuelle du CPU
frequence_CPU = psutil.cpu_freq().current #On met .current pour avoir la fréquence actuelle du CPU, sans .current on aura toutes les infos sur la fréquence (fréquence actuelle, max et min)
print("La fréquence actuelle du CPU est de ", frequence_CPU, "MHz")

#Pourcentage d'utilisation du CPU (permet de savoir si le CPU est plus ou moins occupé à réaliser des tâches)
utilization_CPU = psutil.cpu_percent(interval=2) #On met interval = 2, c'est-à-dire qu'on mesure l'activité du CPU pendant 2s.
print("Le pourcentage d'utilisation du CPU est de ", utilization_CPU, "%")


#Informations sur la mémoire