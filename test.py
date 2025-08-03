import tensorflow as tf
import numpy as np
from tensorflow.keras.utils import load_img, img_to_array
import os


model_path = 'my_model_finetuned.keras'
img_path = 'test.jpg'  # тут тестовое

# загрузка модели
model = tf.keras.models.load_model(model_path)

# размер должен совпадать с тем что в обучении
img_size = (224, 224)

img = load_img(img_path, target_size=img_size)
img_array = img_to_array(img)
img_array = np.expand_dims(img_array, axis=0) / 255.0

predictions = model.predict(img_array)
class_idx = np.argmax(predictions)
confidence = np.max(predictions)

class_names = sorted(os.listdir("car_brand_classifier/data"))

# кто не пьет тот не показывает результатов
print(f"🔍 Класс: {class_names[class_idx]}")
print(f"📈 Уверенность: {confidence:.2%}")