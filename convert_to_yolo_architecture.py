# Script: create-labels-complete.py
import os
import glob

# Chemin de base
BASE_DIR = r"C:\Users\Dell\Desktop\SURVEILLANCE INTELLIGENTE DU TRAFIC\Accident-Detection-System\yolo_dataset"

def create_labels_for_folder(image_folder, label_folder, class_id):
    """Crée les fichiers labels pour un dossier d'images"""
    print(f"📁 Traitement: {os.path.basename(image_folder)}")
    
    # Vérifier si le dossier images existe
    if not os.path.exists(image_folder):
        print(f"   ❌ Dossier introuvable: {image_folder}")
        return 0
    
    # Créer le dossier labels s'il n'existe pas
    os.makedirs(label_folder, exist_ok=True)
    
    # Compter les images
    image_files = []
    for ext in ["*.jpg", "*.jpeg", "*.png", "*.JPG", "*.JPEG", "*.PNG"]:
        image_files.extend(glob.glob(os.path.join(image_folder, ext)))
    
    print(f"   📸 {len(image_files)} images trouvées")
    
    # Créer un fichier .txt pour chaque image
    labels_created = 0
    for image_path in image_files:
        image_name = os.path.splitext(os.path.basename(image_path))[0]
        label_file = os.path.join(label_folder, f"{image_name}.txt")
        
        # Créer le fichier label (vide pour l'instant)
        if not os.path.exists(label_file):
            with open(label_file, 'w') as f:
                # Fichier vide - vous ajouterez les annotations plus tard
                pass
            labels_created += 1
    
    print(f"   📝 {labels_created} fichiers labels créés")
    return labels_created

def main():
    print("🚀 CRÉATION DES LABELS COMPLÈTE (TRAIN + TEST)")
    print("=" * 60)
    
    total_labels = 0
    
    # ==================== TRAIN ====================
    print("\n🎯 DOSSIER TRAIN:")
    print("-" * 30)
    
    # Dossier 1: Train - Accident
    image_folder1 = os.path.join(BASE_DIR, "images", "train", "Accident")
    label_folder1 = os.path.join(BASE_DIR, "labels", "train", "accident")
    total_labels += create_labels_for_folder(image_folder1, label_folder1, 0)
    
    # Dossier 2: Train - Non Accident  
    image_folder2 = os.path.join(BASE_DIR, "images", "train", "Non Accident")
    label_folder2 = os.path.join(BASE_DIR, "labels", "train", "non_accident")
    total_labels += create_labels_for_folder(image_folder2, label_folder2, 1)
    
    # ==================== TEST ====================
    print("\n🎯 DOSSIER TEST:")
    print("-" * 30)
    
    # Dossier 3: Test - Accident
    image_folder3 = os.path.join(BASE_DIR, "images", "test", "Accident")
    label_folder3 = os.path.join(BASE_DIR, "labels", "test", "accident")
    total_labels += create_labels_for_folder(image_folder3, label_folder3, 0)
    
    # Dossier 4: Test - Non Accident  
    image_folder4 = os.path.join(BASE_DIR, "images", "test", "Non Accident")
    label_folder4 = os.path.join(BASE_DIR, "labels", "test", "non_accident")
    total_labels += create_labels_for_folder(image_folder4, label_folder4, 1)
    
    # ==================== FICHIERS DE CONFIG ====================
    print("\n⚙️ CRÉATION DES FICHIERS DE CONFIGURATION:")
    print("-" * 40)
    
    # Créer le fichier classes.txt
    classes_file = os.path.join(BASE_DIR, "classes.txt")
    with open(classes_file, 'w', encoding='utf-8') as f:
        f.write("accident\nnon_accident")
    print(f"🏷️ Fichier classes.txt créé")
    
    # Créer le fichier dataset.yaml
    yaml_content = f"""# YOLO Dataset Configuration
path: {BASE_DIR}
train: images/train
val: images/test

# Classes
nc: 2
names:
  0: accident
  1: non_accident
"""
    yaml_file = os.path.join(BASE_DIR, "dataset.yaml")
    with open(yaml_file, 'w', encoding='utf-8') as f:
        f.write(yaml_content)
    print(f"⚙️ Fichier dataset.yaml créé")
    
    # ==================== RÉSULTAT FINAL ====================
    print("\n🎉 TERMINÉ !")
    print("=" * 40)
    print(f"📊 Total fichiers labels créés: {total_labels}")
    print(f"📁 Structure créée:")
    print(f"   ✅ labels/train/accident/")
    print(f"   ✅ labels/train/non_accident/")  
    print(f"   ✅ labels/test/accident/")
    print(f"   ✅ labels/test/non_accident/")
    print(f"   ✅ classes.txt")
    print(f"   ✅ dataset.yaml")
    
    # Vérification finale
    print(f"\n🔍 VÉRIFICATION:")
    for split in ["train", "test"]:
        for class_name in ["accident", "non_accident"]:
            label_dir = os.path.join(BASE_DIR, "labels", split, class_name)
            if os.path.exists(label_dir):
                label_count = len(glob.glob(os.path.join(label_dir, "*.txt")))
                print(f"   📂 {split}/{class_name}: {label_count} labels")

if __name__ == "__main__":
    main()