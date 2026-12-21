import os
from keras._tf_keras.keras.preprocessing.image import ImageDataGenerator
# pip install keras
# pip install tensorflow (Supports Python 3.8 – 3.11)

from keras._tf_keras.keras.models import Sequential
from keras._tf_keras.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense

# Load all the Images from Dataset folder 
def total_files(folder_path):
    num_files = len([f for f in os.listdir(folder_path) if os.path.isfile(os.path.join(folder_path, f))])
    return num_files

# Folder path
train_files_healthy = "Dataset/Train/Train/Healthy"
train_files_powdery = "Dataset/Train/Train/Powdery"
train_files_rust = "Dataset/Train/Train/Rust"

test_files_healthy = "Dataset/Test/Test/Healthy"
test_files_powdery = "Dataset/Test/Test/Powdery"
test_files_rust = "Dataset/Test/Test/Rust"

valid_files_healthy = "Dataset/Validation/Validation/Healthy"
valid_files_powdery = "Dataset/Validation/Validation/Powdery"
valid_files_rust = "Dataset/Validation/Validation/Rust"

# Count the no. of files/images available in each classes of Dataset
print("Number of healthy leaf images in training set", total_files(train_files_healthy)) # 441
print("Number of powder leaf images in training set", total_files(train_files_powdery)) #441
print("Number of rusty leaf images in training set", total_files(train_files_rust))

print("========================================================")

print("Number of healthy leaf images in test set", total_files(test_files_healthy))
print("Number of powder leaf images in test set", total_files(test_files_powdery))
print("Number of rusty leaf images in test set", total_files(test_files_rust))

print("========================================================")

print("Number of healthy leaf images in validation set", total_files(valid_files_healthy))
print("Number of powder leaf images in validation set", total_files(valid_files_powdery))
print("Number of rusty leaf images in validation set", total_files(valid_files_rust))

'''
# To Display the Image (Optional)
from PIL import Image
import IPython.display as display
# Error: No module named 'PIL'
# Solution: pip install pillow
# Error: No module named 'IPython'
# Solution: pip install IPython 

image_path = 'Dataset/Train/Train/Healthy/8ce77048e12f3dd4.jpg'

with open(image_path, 'rb') as f:
    display.display(display.Image(data=f.read(), width=500))

image_path = 'Dataset/Train/Train/Rust/80f09587dfc7988e.jpg'

with open(image_path, 'rb') as f:
    display.display(display.Image(data=f.read(), width=500))
'''

# Data argumentation using "ImageDataGenerator" module
# Create multiple new images from existing single image - using zoom, flip, shear technique (in Heap/Dynamic memory)
# Exaple: 400(Actual)+300(Generated) = 700(Total)
#from keras._tf_keras.keras.preprocessing.image import ImageDataGenerator
# pip install keras
# pip install tensorflow (Supports Python 3.8 – 3.11) or Refer Youtube

train_datagen = ImageDataGenerator(rescale=1./255, shear_range=0.2, zoom_range=0.2, horizontal_flip=True)
test_datagen = ImageDataGenerator(rescale=1./255)


train_generator = train_datagen.flow_from_directory('Dataset/Train/Train',
                                                    target_size=(225, 225),
                                                    batch_size=32,
                                                    class_mode='categorical')

validation_generator = test_datagen.flow_from_directory('Dataset/Validation/Validation',
                                                        target_size=(225, 225),
                                                        batch_size=32,
                                                        class_mode='categorical')
# Building Deep learing model CNN model
# CNN - For Image Dataset, ANN - Numerical dataset, Time series Dataset
# CNN Model 2 types - Sequential, Functional
# Sequential - Passing the Data from One layer to another layer and do the Conv2D (Convolutional operation)
# Conv2D (Convolutional operation)
# MaxPooling - 
# Flatten - Multi dienional data to Single vector
# Dense - Input/output layer
#from keras._tf_keras.keras.models import Sequential
#from keras._tf_keras.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense
# pip install pillow
# pip install scipy
model = Sequential()
model.add(Conv2D(32, (3, 3), input_shape=(225, 225, 3), activation='relu'))
# 32 kernel, 3x3 Feet, 225 height & width, 3 channel, 'relu' formula = Max of 0,Z
model.add(MaxPooling2D(pool_size=(2, 2)))
# Max pool of size 2x2
model.add(Conv2D(64, (3, 3), activation='relu')) # 64 kernel, 3x3 Feet
model.add(MaxPooling2D(pool_size=(2, 2)))
model.add(Flatten())
model.add(Dense(64, activation='relu'))
model.add(Dense(3, activation='softmax')) # 3 = No. of classes

model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy']) # Comiple the Model

# Train the Model
history = model.fit(train_generator,
                    batch_size=16, # Can be 32, if the validation images are more (In this case 20 images, so used 16)
                    epochs=5, # Forward propagetion and then Backward propagetion and finally calculate & update the weight
                    # epochs no. can be increased to get High Accuracy
                    validation_data=validation_generator,
                    validation_batch_size=16
                    ) # Get the Accuacy % Train %, Validation %


'''
# Plot the Accuracy Graph
from matplotlib import pyplot as plt
from matplotlib.pyplot import figure
import seaborn as sns
# pip install matplotlib
# pip install seaborn

sns.set_theme()
sns.set_context("poster")

figure(figsize=(25, 25), dpi=100)

plt.plot(history.history['accuracy']
plt.plot(history.history['val_accuracy'])
plt.title('model accuracy')
plt.ylabel('accuracy')
plt.xlabel('epoch')
plt.legend(['train', 'val'], loc='upper left')
plt.show()
'''

model.save("model.h5")

'''
# Test one image
from keras._tf_keras.keras.models import load_model
from keras._tf_keras.keras.preprocessing.image import load_img, img_to_array
import numpy as np

model =load_model('model.h5')

labels = {0: 'Healthy', 1: 'Powdery', 2: 'Rust'}

def getResult(image_path):
    img = load_img(image_path, target_size=(225, 225)
    x = img_to_array(img)
    x = x.astype('float32') / 255.
    x = np.expand_dims(x, axis=0)
    predictions = model.predict(x)[0]
    return predictions

predictions = getResult('Dataset/Test/Test/Healthy/8f2071c7987e86ea.jpg')


#predictions = model.predict(x)
#predictions[0]

predicted_label = labels[np.argmax(predictions)]
# print(str(predicted_label))

labels = train_generator.class_indices
labels = {v: k for k, v in labels.items()}
labels


predicted_label = labels[np.argmax(predictions)]
print(predicted_label)
'''


