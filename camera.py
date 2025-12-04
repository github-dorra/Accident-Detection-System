import cv2
from detection import AccidentDetectionModel
import numpy as np
import os

model = AccidentDetectionModel('mon_classifieur_accident_complet.h5')
font = cv2.FONT_HERSHEY_SIMPLEX

def startapplication():
    video = cv2.VideoCapture('Demo.gif') 
    
    # Ajoutez la vérification d'ouverture de fichier pour la robustesse (Optionnel mais recommandé)
    if not video.isOpened():
        print("Erreur: Le fichier vidéo n'a pas pu être ouvert.")
        return 

    while True:
        ret, frame = video.read()
        
        # <<<< CORRECTION CRITIQUE >>>>
        # Sortir de la boucle si la lecture échoue (fin de la vidéo ou erreur)
        if not ret:
            print("Fin de la vidéo atteinte. Arrêt du traitement.")
            break 
        # <<<< FIN DE LA CORRECTION >>>>
        
        gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        roi = cv2.resize(gray_frame, (250, 250))

        pred, prob = model.predict_accident(roi[np.newaxis, :, :])
        # ... (suite du traitement et affichage)
        
        if cv2.waitKey(33) & 0xFF == ord('q'):
            break # Utilisez break au lieu de return pour permettre la libération des ressources

        cv2.imshow('Video', frame)

    video.release() 
    cv2.destroyAllWindows() 


if __name__ == '__main__':
    startapplication()