from tensorflow.keras.models import load_model
import numpy as np

class AccidentDetectionModel(object):

    class_nums = ['Accident', "No Accident"]

    def __init__(self, model_complete_file):          
        self.loaded_model = load_model(model_complete_file) 
        
        self.loaded_model.make_predict_function()
    def predict_accident(self, img):
        self.preds = self.loaded_model.predict(img)
        return AccidentDetectionModel.class_nums[np.argmax(self.preds)], self.preds