import cv2
import numpy as np
from keras.models import load_model

# Load pre-trained facial recognition model
model = load_model('path_to_your_model.h5')

def detect_emotion(frame):
    # Pre-process frame and make prediction
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)
    
    for (x, y, w, h) in faces:
        roi_gray = gray[y:y + h, x + w]
        roi_gray = cv2.resize(roi_gray, (48, 48))
        roi_gray = roi_gray / 255.0
        roi_gray = np.expand_dims(roi_gray, axis=0)
        roi_gray = np.expand_dims(roi_gray, axis=-1)
        
        prediction = model.predict(roi_gray)
        emotion = np.argmax(prediction)
        return emotion
    return None

# Code for creating dataframe of feteched playlist

emotion_dict = {0:"Angry",1:"Disgusted",2:"Fearful",3:"Happy",4:"Neutral",5:"Sad",6:"Surprised"}
music_dist = {
    0: {
        'uri': 'https://open.spotify.com/playlist/3OM6EwcQdTl7Ca6GqAReS5?si=0f85eb72a5614bb1',
        'album': 'angry Album Name',
        'singer': 'angry Singer'
    },
    1: {
        'uri': 'https://open.spotify.com/playlist/6U9QYnqBv7OnbPwxwZeHjc?si=526711d870f74ef2',
        'album': 'disgusted Album Name',
        'singer': 'disgusted Singer'
    },
     2: {
     'uri': 'https://open.spotify.com/playlist/2qM28DGVJcI0CqQZzOUK7y?si=404637c6c88b45eb',
     'album': 'fearful Album Name',
     'singer': 'fearful Singer'
    },
    3: {
     'uri': 'https://open.spotify.com/playlist/0bltczVZzL9YLDDOFAfEAn?si=6e2ad49e148545dc',
     'album': 'happy Album Name',
     'singer': 'happy Singer'
   },
     4: {
     'uri': 'https://open.spotify.com/playlist/23XMxeXsMx2PYJhv0kxQx9?si=95bd545927ce435b',
     'album': 'neutral Album Name',
     'singer': 'neutral Singer'
   },
    5: {
     'uri': 'https://open.spotify.com/playlist/1QeUuinHXoc1aG7CCB1NOb?si=d7f908ef498a4163',
     'album': 'Sad Album Name',
     'singer': 'Sad Singer'
    },
    6: {
    'uri': 'https://open.spotify.com/playlist/0Uc7uMR6pTBL56mGhtBpvl?si=4a6321de0fb2447e',
    'album': 'surprised Album Name',
    'singer': 'surprised Singer'
   },

    # Add more mappings based on your model's emotion labels
}