import tensorflow as tf
import numpy as np
from PIL import Image
from matplotlib.pyplot import imshow
import os



def names(number):
    if number == 0:
        return 'Non Demented'
    elif number == 1:
        return 'Mild Dementia'
    elif number == 2:
        return 'Moderate Dementia'
    elif number == 3:
        return 'Very Mild Dementia'
    else:
        return 'Error in Prediction'

def classify_image(model_path, image_path):
    MY_model = tf.keras.models.load_model(model_path)
    print(MY_model)
    img = Image.open(image_path)
    x = np.array(img.resize((128, 128)))
    x = x.reshape(1, 128, 128, 3)
    
    res = MY_model.predict_on_batch(x)
    classification = np.where(res == np.amax(res))[1][0]
    print(classification)
    confidence = res[0][classification] * 100 
    class_name = names(classification)  
    
    imshow(img)
    
    print(f"{confidence:.2f}% Confidence This Is {class_name}")
    
    return confidence, class_name

# print(classify_image(model_path, image_path))
