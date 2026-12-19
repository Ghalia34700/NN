from tensorflow.keras import layers , models

def build_cnn(input_shape = (128,128,3) ):
    model = models. Sequential([
        layers. Input(shape=input_shape),
        layers. Conv2D(16, (3, 3), activation='relu'),
        layers. MaxPooling2D(),
    ])
    return model