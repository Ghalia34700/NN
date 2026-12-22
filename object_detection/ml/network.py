from tensorflow.keras import layers , models

def build_cnn(input_shape = (128,128,3) ):
    model = models. Sequential([
        layers. Input(shape=input_shape),

        layers. Conv2D(16, (3, 3), activation='relu'),
        layers. MaxPooling2D(),

        layers. Conv2D(32, (3, 3), activation='relu'),
        layers. MaxPooling2D(),

        layers. Conv2D(64, (3, 3), activation='relu'),
        layers. MaxPooling2D(),

        layers. Flatten(),

        layers. Dense(128, activation='relu'),
        layers. Dense(10, activation='sigmoid'),

    ])
    return model

if __name__ == "__main__":
    model = build_cnn()
    model.summary()