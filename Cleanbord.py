# Ce projet consiste à créer un script de surveillance de performance.
# Il surveille l'état du disque dur, la mémoire RAM et le processeur.

import time
import smtplib as sm
import psutil as ps
from email.message import EmailMessage

print("Début du script")
time.sleep(1)

# 1. ANALYSE DES COMPOSANTS
print("Analyse des composants en cours...")

# Analyse du Processeur (CPU)
percentage_cpu = ps.cpu_percent(interval=1)

# Analyse de la Mémoire RAM
stats_ram = ps.virtual_memory()
ram_totale_go = stats_ram.total / (1024**3)
ram_utilise_go = stats_ram.used / (1024**3)
ram_dispo_go = stats_ram.available / (1024**3)
ram_pourcentage = stats_ram.percent

# Analyse du Disque Dur (Racine '/')
stats_disque = ps.disk_usage('/')
disque_total_go = stats_disque.total / (1024**3)
disque_utilise_go = stats_disque.used / (1024**3)
disque_libre_go = stats_disque.free / (1024**3)

# Affichage local dans le terminal (pour le suivi)
print(f"💻 CPU : {percentage_cpu}%")
print(f"🧠 RAM : {ram_utilise_go:.2f} Go / {ram_totale_go:.2f} Go ({ram_pourcentage}%)")
print(f"💾 Disque Libre : {disque_libre_go:.2f} Go / {disque_total_go:.2f} Go")

# 2. SYSTÈME D'ALERTE Inteligent
# On déclenche l'alerte uniquement si le CPU ou la RAM dépasse 80%
SEUIL_ALERTE = 80

if percentage_cpu > SEUIL_ALERTE or ram_pourcentage > SEUIL_ALERTE:
    print("\n🚨 SEUIL D'ALERTE ATTEINT ! Préparation du mail...")
    
    # Configuration de l'email
    msg = EmailMessage()
    msg['Subject'] = "🚨🚨🚨🚨 Alerte performance PC"  # Corrigé avec un S majuscule
    msg["From"] = "aiglefils76@gmail.com"
    msg["To"] = "deepjohnny001@gmail.com"  # Adresse nettoyée
    
    # Création d'un corps de texte propre et aligné
    body = (
        f"--- Rapport de performance Ordinateur Portable ---\n\n"
        f"🖥️ Utilisation CPU : {percentage_cpu}%\n"
        f"🧠 Utilisation RAM : {ram_pourcentage}% ({ram_utilise_go:.2f} Go / {ram_totale_go:.2f} Go)\n"
        f"💾 Espace Disque Libre : {disque_libre_go:.2f} Go\n\n"
        f"Attention, votre système dépasse le seuil critique de {SEUIL_ALERTE}% !"
    )
    msg.set_content(body)
    
    # 3. CONNEXION ET ENVOI SMTP
    print("Connexion au serveur SMTP de Gmail...")
    serveur = "smtp.gmail.com"
    port = 587
    
    try:
        # Initialisation de la connexion
        connexion = sm.SMTP(serveur, port)
        
        # Sécurisation du tunnel (STARTTLS)
        connexion.starttls()
        
        # Authentification sécurisée
        connexion.login("aiglefils76@gmail.com", "gclt xdwz lmsx hfdt")
        
        # Expédition
        connexion.send_message(msg)
        print("📨 Mail d'alerte envoyé avec succès !")
        
    except Exception as e:
        print(f"❌ Erreur lors de l'envoi du mail : {e}")
        
    finally:
        # Fermeture propre de la session
        connexion.quit()
        print("Connexion SMTP fermée.")
else:
    print("\n✅ RAS : Les performances de l'ordinateur sont stables.")