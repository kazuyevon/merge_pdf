# Fusionneur de PDF Flexible

Ce script Python permet de fusionner plusieurs fichiers PDF de manière simple et ordonnée. Il est spécifiquement optimisé pour l'**impression professionnelle**, garantissant une fusion sans perte et le maintien du profil colorimétrique **CMJN (CMYK)**.

## Fonctionnalités

- **Qualité Impression** : Utilise Ghostscript pour une fusion sans perte, conservant les vecteurs et les images en haute résolution.
- **Profil Colorimétrique CMJN (CMYK)** : Force la conversion et le maintien de l'espace colorimétrique CMJN, essentiel pour l'envoi en imprimerie.
- **Tri Numérique Automatique** : Le script identifie les fichiers PDF commençant par un chiffre et les assemble dans l'ordre numérique (ex: `1_intro.pdf`, `2_corps.pdf`, `10_fin.pdf`).
- **Mode Interactif** : Demande le nombre de fichiers à fusionner pour vérification, ou permet de tout fusionner d'un coup.
- **Gestion de Sortie** : Crée automatiquement un sous-dossier `fusion_resultat/` pour y placer le fichier final.
- **Multi-plateforme** : Détecte automatiquement l'installation de Ghostscript sur Windows et Linux.

## Prérequis

### 1. Ghostscript
Le script utilise Ghostscript (`gs`) pour le traitement des PDF (conversion en CMYK et fusion).

- **Linux** (Debian/Ubuntu) :
  ```bash
  sudo apt install ghostscript
  ```
- **Windows** : 
  Téléchargez et installez Ghostscript depuis le [site officiel](https://ghostscript.com/releases/gsdnld.html). Le script cherchera automatiquement dans les répertoires d'installation par défaut.

### 2. Python 3
Aucune bibliothèque tierce (pip) n'est nécessaire, le script utilise uniquement des modules standards.

## Utilisation

1. Placez vos fichiers PDF dans le même dossier que le script `merge.py`.
2. Renommez vos fichiers pour qu'ils commencent par un chiffre suivi de l'ordre souhaité (ex: `1_recto.pdf`, `2_verso.pdf`).
3. Lancez le script :
   ```bash
   python merge.py
   ```
4. Suivez les instructions à l'écran :
   - Indiquez le nombre de fichiers attendus (ou appuyez sur **Entrée** pour tout fusionner).
5. Récupérez votre fichier fusionné dans le dossier `fusion_resultat/document_fusionne.pdf`.

## Structure du projet

```text
.
├── 1_premiere_page.pdf
├── 2_seconde_page.pdf
├── merge.py
└── fusion_resultat/
    └── document_fusionne.pdf  <-- Résultat final
```

## Auteur
Fabrice Thiébaut.
