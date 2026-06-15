import os
import cv2
import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, models

# Define classes
CLASSES = ['Healthy', 'Early Blight', 'Late Blight', 'Leaf Mold']

def create_synthetic_leaf(class_name, size=64):
    # Base green leaf background
    img = np.zeros((size, size, 3), dtype=np.uint8)
    
    # Fill with green (leaf base)
    img[:, :, 1] = np.random.randint(180, 240, (size, size), dtype=np.uint8) # Green channel high
    img[:, :, 0] = np.random.randint(40, 80, (size, size), dtype=np.uint8)   # Red channel low
    img[:, :, 2] = np.random.randint(40, 80, (size, size), dtype=np.uint8)   # Blue channel low
    
    # Add leaf structure - central vein (darker green line)
    cv2.line(img, (size//2, 0), (size//2, size), (20, 100, 20), 2)
    
    if class_name == 'Healthy':
        # Healthy leaf, keep clean
        pass
        
    elif class_name == 'Early Blight':
        # Early Blight: Brown circular spots with concentric rings
        num_spots = np.random.randint(2, 6)
        for _ in range(num_spots):
            cx = np.random.randint(10, size - 10)
            cy = np.random.randint(10, size - 10)
            r = np.random.randint(4, 9)
            # Draw concentric rings of brown (low green, moderate red/blue)
            cv2.circle(img, (cx, cy), r, (30, 50, 100), -1) # Outer dark spot
            cv2.circle(img, (cx, cy), r - 2, (50, 75, 140), -1) # Inner rings
            cv2.circle(img, (cx, cy), 1, (20, 30, 60), -1)
            
    elif class_name == 'Late Blight':
        # Late Blight: Large dark/black water-soaked irregular patches
        num_patches = np.random.randint(1, 4)
        for _ in range(num_patches):
            cx = np.random.randint(15, size - 15)
            cy = np.random.randint(15, size - 15)
            rx = np.random.randint(8, 16)
            ry = np.random.randint(8, 16)
            # Create irregular ellipse
            axes = (rx, ry)
            angle = np.random.randint(0, 180)
            cv2.ellipse(img, (cx, cy), axes, angle, 0, 360, (20, 30, 40), -1)
            
    elif class_name == 'Leaf Mold':
        # Leaf Mold: Pale yellow chlorotic patches on top
        num_molds = np.random.randint(3, 7)
        for _ in range(num_molds):
            cx = np.random.randint(10, size - 10)
            cy = np.random.randint(10, size - 10)
            r = np.random.randint(6, 12)
            # Draw soft yellow fuzzy spot (increase red and green, keep blue low)
            overlay = img.copy()
            cv2.circle(overlay, (cx, cy), r, (150, 220, 220), -1)
            # blend
            img = cv2.addWeighted(overlay, 0.4, img, 0.6, 0)
            
    # Add random pixel noise
    noise = np.random.randint(-15, 15, img.shape)
    img = np.clip(img.astype(np.int16) + noise, 0, 255).astype(np.uint8)
    
    return img

def generate_dataset(samples_per_class=100):
    X = []
    y = []
    
    for label_idx, class_name in enumerate(CLASSES):
        for _ in range(samples_per_class):
            img = create_synthetic_leaf(class_name)
            X.append(img)
            y.append(label_idx)
            
    return np.array(X, dtype=np.float32) / 255.0, np.array(y, dtype=np.int32)

def train_model():
    os.makedirs('models', exist_ok=True)
    os.makedirs('static/images', exist_ok=True)
    
    print("Generating leaf disease image dataset...")
    X, y = generate_dataset(150)
    print(f"Dataset generated. Shape: {X.shape}, labels shape: {y.shape}")
    
    # Save a few sample images for UI showcase
    for i, class_name in enumerate(CLASSES):
        # find first instance
        idx = np.where(y == i)[0][0]
        # convert back to 0-255 uint8 BGR
        sample_img = (X[idx] * 255.0).astype(np.uint8)
        # resize for display
        sample_img = cv2.resize(sample_img, (256, 256))
        filename = f"static/images/sample_{class_name.lower().replace(' ', '_')}.jpg"
        cv2.imwrite(filename, sample_img)
        print(f"Saved sample image to {filename}")
        
    # Build CNN Model
    print("Building CNN model...")
    model = models.Sequential([
        layers.Input(shape=(64, 64, 3)),
        layers.Conv2D(32, (3, 3), activation='relu'),
        layers.MaxPooling2D((2, 2)),
        layers.Conv2D(64, (3, 3), activation='relu'),
        layers.MaxPooling2D((2, 2)),
        layers.Conv2D(64, (3, 3), activation='relu'),
        layers.Flatten(),
        layers.Dense(64, activation='relu'),
        layers.Dense(len(CLASSES), activation='softmax')
    ])
    
    model.compile(optimizer='adam',
                  loss='sparse_categorical_crossentropy',
                  metrics=['accuracy'])
    
    print("Training CNN model...")
    # Fast training
    model.fit(X, y, epochs=5, batch_size=32, validation_split=0.2)
    
    # Save model
    model.save('models/disease_model.h5')
    print("CNN model saved successfully to models/disease_model.h5")

if __name__ == '__main__':
    train_model()
