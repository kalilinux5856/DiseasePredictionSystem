import pandas as pd
import joblib
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, classification_report

# Download NLTK resources
nltk.download('punkt')
nltk.download('stopwords')

# Load the dataset
data = pd.read_csv('datasets/Symptom2Disease.csv')

# Extract 'label' and 'text' columns
labels = data['label']
symptoms = data['text']

# Text Preprocessing
stop_words = set(stopwords.words('english'))

def preprocess_text(text):
    # Convert to lowercase
    text = text.lower()
    # Remove punctuation and split
    words = [word.strip('.,!?()[]{}') for word in text.split()]
    # Remove stopwords and non-alphabetic words
    words = [word for word in words if word.isalpha() and word not in stop_words]
    return ' '.join(words)

# Apply preprocessing
preprocessed_symptoms = symptoms.apply(preprocess_text)

# Feature Extraction using TF-IDF
tfidf_vectorizer = TfidfVectorizer(max_features=100, ngram_range=(1, 2))
tfidf_features = tfidf_vectorizer.fit_transform(preprocessed_symptoms).toarray()

# Split data into training and testing sets with smaller test size
X_train, X_test, y_train, y_test = train_test_split(tfidf_features, labels, test_size=0.1, random_state=42)

# Train KNN Model with fewer neighbors due to small dataset
knn_classifier = KNeighborsClassifier(n_neighbors=3)
knn_classifier.fit(X_train, y_train)

# Evaluate the model
predictions = knn_classifier.predict(X_test)
accuracy = accuracy_score(y_test, predictions)
print(f'Accuracy: {accuracy:.2f}')
print("\nClassification Report:")
print(classification_report(y_test, predictions))

# Save the trained model and vectorizer
joblib.dump(knn_classifier, 'models/knn_model.pkl')
joblib.dump(tfidf_vectorizer, 'models/tfidf_vectorizer.pkl')

print("\nModel and vectorizer saved successfully!")
