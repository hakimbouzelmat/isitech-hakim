import platform
import psutil


def afficher_infos_systeme():
    print("\n=== Informations système ===")

    systeme = platform.system()
    version = platform.version()
    architecture = platform.architecture()[0]
    hostname = platform.node()
    python_version = platform.python_version()

    print("Système d'exploitation :", systeme)
    print("Version du système      :", version)
    print("Architecture            :", architecture)
    print("Nom de la machine       :", hostname)
    print("Version de Python       :", python_version)


# ------------------------------
# Informations CPU
# ------------------------------
def afficher_infos_cpu():
    print("\n=== Informations CPU ===")

    coeurs_physiques = psutil.cpu_count(logical=False)
    coeurs_logiques = psutil.cpu_count(logical=True)
    utilisation_cpu = psutil.cpu_percent(interval=1)

    print("Cœurs physiques :", coeurs_physiques)
    print("Cœurs logiques  :", coeurs_logiques)
    print("Utilisation CPU :", utilisation_cpu, "%")


# ------------------------------
# Informations mémoire
# ------------------------------
def afficher_infos_memoire():
    print("\n=== Informations mémoire ===")

    memoire = psutil.virtual_memory()

    total_go = round(memoire.total / (1024 ** 3), 2)
    disponible_go = round(memoire.available / (1024 ** 3), 2)
    pourcentage = memoire.percent

    print("Mémoire totale      :", total_go, "Go")
    print("Mémoire disponible  :", disponible_go, "Go")
    print("Utilisation mémoire :", pourcentage, "%")


# ------------------------------
# Informations disques
# ------------------------------
def afficher_infos_disques():
    print("\n=== Informations disques ===")

    partitions = psutil.disk_partitions()

    for partition in partitions:
        print("\nPoint de montage :", partition.mountpoint)

        try:
            usage = psutil.disk_usage(partition.mountpoint)
            print("Utilisation disque :", usage.percent, "%")
        except PermissionError:
            print("Accès refusé (permission insuffisante)")



if __name__ == "__main__":
    print("#############################")
    print("      SysWatch v1.0")
    print("  Surveillance du système")
    print("#############################")

    afficher_infos_systeme()
    afficher_infos_cpu()
    afficher_infos_memoire()
    afficher_infos_disques()
