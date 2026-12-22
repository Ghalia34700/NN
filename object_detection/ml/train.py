import os
# read photos from the directory
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from network import build_cnn

BASE_DIR = os.path.dirname(os.path.abspath(__file__))              # ...\NN\object_detection\ml
DATA_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "..", "data"))  # ...\NN\data

TRAIN_DIR = os.path.join(DATA_DIR, "training_set")
TEST_DIR  = os.path.join(DATA_DIR, "test_set")

for d in (TRAIN_DIR, TEST_DIR):
    print(d)
    for cls in os.listdir(d):
        p = os.path.join(d, cls)
        files = os.listdir(p) if os.path.isdir(p) else []
        print("  ", cls, len(files), files[:3])

# define the image size, batch size, and number of epochs
IMG_SIZE = (128, 128)
BATCH_SIZE = 32
EPOCHS = 5

# sorting the images into batches and normalizing them
HERE = os.path.dirname(__file__)
SAVE_PATH = os.path.join(HERE, "cat_dog_model.h5")


def main():
    # check if the training and test directories exist
    for label, folder in (("training", TRAIN_DIR), ("test", TEST_DIR)):
        if not os.path.isdir(folder):
            print(f"ERROR: {label} folder not found:\n  {folder}")
            print("Fix TRAIN_DIR / TEST_DIR at the top of train.py, then run again.")
            return

    # create the data loaders for training and testing
    data_loaders = ImageDataGenerator(rescale=1.0/255)
    train_images = data_loaders.flow_from_directory(

        TRAIN_DIR,
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode="binary",
        color_mode="rgb",
    )

    test_images = data_loaders.flow_from_directory(

        TEST_DIR,
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode="binary",
        color_mode="rgb",
    )

    # empty network
    model = build_cnn(input_shape=(IMG_SIZE[0], IMG_SIZE[1], 3))
    # compile the model with the Adam optimizer and binary cross-entropy loss

    model.compile(

        optimizer="adam", # minimize the loss function - it works as traniner
        loss="binary_crossentropy", # count the number of misclassifications
        metrics=["accuracy"] # track the accuracy of the model

        ) 

    model.fit(
        train_images,   
        epochs=EPOCHS,
        validation_data=test_images
    )

    model.save(SAVE_PATH)
    print(f"\nDone! Saved your trained network to:\n  {SAVE_PATH}")

if __name__ == "__main__":
    main()
