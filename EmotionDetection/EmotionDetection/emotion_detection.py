import requests

def emotion_detector(text):
    url = "https://api.au-syd.dax.cloud.ibm.com/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict?version=2022-07-01"

    headers = {
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }

    payload = {
        "raw_document": {
            "text": text
        }
    }

    response = requests.post(url, headers=headers, json=payload)

    if response.status_code == 200:
        emotions = response.json()["emotion"]["emotion"]
        anger = emotions["anger"]
        disgust = emotions["disgust"]
        fear = emotions["fear"]
        joy = emotions["joy"]
        sadness = emotions["sadness"]

        dominant_emotion = max(emotions, key=emotions.get)

        return {
            "anger": anger,
            "disgust": disgust,
            "fear": fear,
            "joy": joy,
            "sadness": sadness,
            "dominant_emotion": dominant_emotion
        }

    elif response.status_code == 400:
        return None
