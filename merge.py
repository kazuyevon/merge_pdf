import subprocess
import os
import glob
import re
import platform
import shutil

def get_gs_executable():
    """
    Détermine l'exécutable Ghostscript à utiliser selon le système d'exploitation.
    """
    system = platform.system()
    
    if system == "Windows":
        # Chemins d'installation par défaut courants de Ghostscript sur Windows
        common_paths = [
            r"C:\Program Files\gs\gs10.05.1\bin\gswin64.exe",
            r"C:\Program Files\gs\gs10.04.0\bin\gswin64.exe",
            r"C:\Program Files\gs\gs10.02.1\bin\gswin64.exe",
            r"C:\Program Files\gs\gs9.54.0\bin\gswin64.exe"
        ]
        
        # 1. Vérifier si 'gswin64c' ou 'gswin64' est dans le PATH
        for cmd in ["gswin64c", "gswin64"]:
            if shutil.which(cmd):
                return cmd
                
        # 2. Vérifier les chemins courants
        for path in common_paths:
            if os.path.exists(path):
                return f'"{path}"' # On entoure de guillemets pour gérer les espaces
        
        return "gswin64c" # Repli par défaut
        
    else:
        # Sur Linux/macOS, 'gs' est la commande standard
        if shutil.which("gs"):
            return "gs"
        return "gs" # Repli par défaut

def merge_pdfs():
    """
    Fusionne des fichiers PDF triés par leur préfixe numérique dans un sous-dossier.
    """
    # 1. Demander le nombre de fichiers à l'utilisateur
    try:
        user_input = input("Combien de fichiers PDF souhaitez-vous assembler ? (Entrée pour tous les fichiers numérotés) : ")
        count_target = int(user_input) if user_input.strip() else None
    except ValueError:
        print("Erreur : Veuillez entrer un nombre valide.")
        return

    # 2. Rechercher et trier les fichiers PDF commençant par un chiffre
    all_pdfs = glob.glob("*.pdf")
    
    numbered_files = []
    for f in all_pdfs:
        match = re.match(r'^(\d+)', f)
        if match:
            numbered_files.append((int(match.group(1)), f))
    
    # Trier par le numéro extrait
    numbered_files.sort()
    
    # Extraire uniquement les noms de fichiers triés
    files_to_merge = [f[1] for f in numbered_files]
    
    if not files_to_merge:
        print("Aucun fichier PDF commençant par un chiffre n'a été trouvé.")
        return
        
    if count_target is not None and len(files_to_merge) != count_target:
        print(f"Attention : Vous avez demandé {count_target} fichiers, mais {len(files_to_merge)} fichiers numérotés ont été trouvés.")
        confirm = input("Voulez-vous continuer avec les fichiers trouvés ? (o/n) : ")
        if confirm.lower() != 'o':
            print("Opération annulée.")
            return

    # 3. Gérer le dossier de sortie
    output_dir = "fusion_resultat"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"Dossier de sortie '{output_dir}' créé.")
    
    output_file = os.path.join(output_dir, "document_fusionne.pdf")

    # 4. Détecter l'exécutable Ghostscript
    gs_executable = get_gs_executable()
    
    ghostscript_command = [
        gs_executable,
        "-dBATCH",
        "-dNOPAUSE",
        "-q",
        "-sDEVICE=pdfwrite",
        "-dColorConversionStrategy=/CMYK",
        "-dProcessColorModel=/DeviceCMYK",
        "-dCompatibilityLevel=1.4",
        f"-sOutputFile={output_file}",
    ] + files_to_merge

    # 5. Exécution de la commande
    print(f"Fusion de {len(files_to_merge)} fichiers en cours...")
    # Sur Windows, on utilise shell=True si le chemin contient des guillemets
    use_shell = platform.system() == "Windows"
    
    try:
        # Si on utilise shell=True, la commande doit être une chaîne sur Windows pour éviter des problèmes de quoting
        if use_shell:
            cmd_str = " ".join(ghostscript_command)
            subprocess.run(cmd_str, check=True, shell=True)
        else:
            subprocess.run(ghostscript_command, check=True)
            
        print(f"\nLa fusion a réussi !")
        print(f"Fichiers assemblés dans l'ordre : {', '.join(files_to_merge)}")
        print(f"Le fichier final est disponible ici : '{output_file}'")
    except FileNotFoundError:
        print(f"Erreur : L'exécutable Ghostscript ({gs_executable}) n'a pas été trouvé.")
        print("Vérifiez qu'il est installé et ajouté à votre variable d'environnement PATH.")
    except subprocess.CalledProcessError as e:
        print(f"Erreur lors de la fusion des PDF : {e}")

if __name__ == "__main__":
    merge_pdfs()

