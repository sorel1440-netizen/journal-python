import datetime
import os
import sys

FICHIER_JOURNAL = "journal.txt"

def ouvrir_journal():
    """Ouvre le fichier journal dans l'éditeur par défaut du système."""
    if os.path.exists(FICHIER_JOURNAL):
        if sys.platform == "win32":
            os.startfile(FICHIER_JOURNAL)
        elif sys.platform == "darwin":
            os.system(f"open {FICHIER_JOURNAL}")
        else:
            os.system(f"xdg-open {FICHIER_JOURNAL}")
    else:
        print("📭 Le journal est vide pour l'instant.")

def lire_journal():
    """Affiche tout l'historique du journal dans le terminal."""
    if not os.path.exists(FICHIER_JOURNAL):
        print("\n📭 Le journal est vide pour l'instant.\n")
        return
    
    print("\n" + "="*50)
    print("         📖 HISTORIQUE DU JOURNAL")
    print("="*50)
    with open(FICHIER_JOURNAL, "r", encoding="utf-8") as f:
        contenu = f.read()
        if contenu.strip():
            print(contenu)
        else:
            print("Le journal est vide.")
    print("="*50 + "\n")

def ecrire_entree(pensee):
    """Enregistre une pensée dans le journal avec la date et l'heure."""
    maintenant = datetime.datetime.now()
    horodatage = maintenant.strftime("[%d/%m/%Y à %H:%M:%S]")
    
    entree = f"{horodatage}\n{pensee}\n{'-'*40}\n"
    
    with open(FICHIER_JOURNAL, "a", encoding="utf-8") as f:
        f.write(entree)
    
    print(f"\n✅ Pensée enregistrée le {horodatage}\n")

def menu():
    print("\n" + "="*50)
    print("       🔐 JOURNAL DE BORD SÉCURISÉ")
    print("="*50)
    print("  [1] ✍️  Écrire une nouvelle pensée")
    print("  [2] 📖  Lire l'historique du journal")
    print("  [3] 📂  Ouvrir le fichier journal.txt")
    print("  [4] ❌  Quitter")
    print("="*50)

def main():
    print("\n🔐 Bienvenue dans votre Journal de Bord Sécurisé !")
    
    while True:
        try:
            menu()
            choix = input("👉 Votre choix (1/2/3/4) : ").strip()
            
            if choix == "1":
                try:
                    pensee = input("\n✍️  Entrez votre pensée : ").strip()
                    if pensee:
                        ecrire_entree(pensee)
                        # Ouvre automatiquement le fichier après chaque écriture
                        ouvrir_journal()
                    else:
                        print("⚠️  Vous n'avez rien écrit !")
                        
                except KeyboardInterrupt:
                    print("\n\n⚠️  Saisie annulée. Retour au menu...\n")
            
            elif choix == "2":
                lire_journal()
            
            elif choix == "3":
                ouvrir_journal()
            
            elif choix == "4":
                print("\n👋 À bientôt ! Journal fermé proprement.\n")
                break
            
            else:
                print("\n⚠️  Choix invalide. Tapez 1, 2, 3 ou 4.\n")
        
        except KeyboardInterrupt:
            print("\n\n👋 Programme interrompu. À bientôt !\n")
            break

if __name__ == "__main__":
    main()



