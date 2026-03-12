import pandas as pd
import numpy as np
import re
from nltk.corpus import stopwords
import nltk
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score
import json
from deep_translator import GoogleTranslator
import time

nltk.download("stopwords")

class AI():
    def __init__(self):
        self.sentiment_mapping = {
            'empty': 0,
            'hate': 1,
            'anger': 2,
            'worry': 3,
            'boredom': 4,
            'sadness': 5,
            'neutral': 6,
            'relief': 7,
            'fun': 8,
            'happiness': 9,
            'surprise': 10,
            'enthusiasm': 11,
            'love': 12
        }
        self.inverse_sentiment_mapping = {v: k for k, v in self.sentiment_mapping.items()}

    def fit_ai(self, sm):
        data = pd.read_csv("tweet_emotions.csv")
        data['sentiment'] = data['sentiment'].map(self.sentiment_mapping)
        data['content'] = data['content'].apply(self.process_text)

        x = data['content']
        y = np.array(data['sentiment'])
        train_x, test_x, train_y, test_y = train_test_split(x, y, test_size=0.15, random_state=33)

        self.vectorizer = CountVectorizer(max_features=100)
        train_x = self.vectorizer.fit_transform(train_x).toarray()
        test_x = self.vectorizer.transform(test_x).toarray()

        self.rf = RandomForestClassifier(n_estimators=100)
        self.rf.fit(train_x, train_y)

        test_predict_proba = self.rf.predict_proba(test_x)
        raw_truth = roc_auc_score(test_y, test_predict_proba, multi_class='ovr', average='micro')
        truth = int((raw_truth % 1) * 100)

        print("Model başarı oranı:", truth)

        self.emotion_analyze(truth, sm)

        return truth

        
    
    def process_text(self, text):
        text = re.sub("[^a-zA-Z]", " ", text)
        text = text.lower()
        text = text.split()
        swords = set(stopwords.words("english"))
        text = [word for word in text if word not in swords]
        return " ".join(text)

    def emotion_analyze(self, truth, sm):
        results = []
        total_comments = 0
        processed_comments = 0

        if truth > 70:
            with open(f'{sm}.json', 'r', encoding='utf-8-sig') as file:
                test = json.load(file)
                total_comments = len(test)
            
            for item in test:
                name = item.get('Name', 'İsim bulunamadı')
                comment = item.get('Comment', 'Yorum bulunamadı')
                if comment:
                    try:
                        translated_comment = GoogleTranslator(source='auto', target='en').translate(comment)
                    except Exception as e:
                        print(f"Çeviri sırasında bir hata oluştu: {e}")
                        continue

                    if translated_comment is None:
                        print("Çeviri yapılamadı, yorum 'None' tipinde.")
                        continue
                    
                    processed_text = self.process_text(translated_comment)
                    vectorized_text = self.vectorizer.transform([processed_text]).toarray()
                    prediction = self.rf.predict(vectorized_text)
                    predicted_emotion = self.inverse_sentiment_mapping[prediction[0]]

                    results.append({
                        "Yorum": translated_comment,
                        "Duygu": predicted_emotion
                    })

                    processed_comments += 1
                    completion_percentage = (processed_comments / total_comments) * 100
                    print(f"Yorum işleme tamamlanma yüzdesi: {completion_percentage:.2f}%")

        df = pd.DataFrame(results)
        df.to_excel('results.xlsx', index=False)

        print("Tüm yorumlar işlendi.")

