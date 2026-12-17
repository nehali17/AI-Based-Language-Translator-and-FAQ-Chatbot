import nltk
import string
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Download necessary NLTK resources
nltk.download('punkt')

# Sample FAQs
faq_data = {
    "what is your name": "I am an FAQ Chatbot!",
    "how can i track my order": "You can track your order using the link sent to your email.",
    "what is your return policy": "You can return any item within 30 days.",
    "what payment methods are accepted": "We accept credit/debit cards and PayPal.",
    "how to contact support": "You can contact support via our help center or call us."
}

# Preprocess text: lowercase and remove punctuation
def preprocess(text):
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    return text

# Main chatbot function
def chatbot():
    print("FAQ Chatbot 🤖 (type 'exit' to quit)")
    
    questions = list(faq_data.keys())
    responses = list(faq_data.values())

    processed_questions = [preprocess(q) for q in questions]

    vectorizer = CountVectorizer().fit_transform(processed_questions)

    while True:
        user_input = input("You: ")
        if user_input.lower() == 'exit':
            print("FAQ Chatbot: Goodbye!")
            break

        user_processed = preprocess(user_input)
        user_vec = CountVectorizer().fit(processed_questions + [user_processed])
        vectors = user_vec.transform(processed_questions + [user_processed])
        similarity = cosine_similarity(vectors[-1], vectors[:-1])
        best_match = similarity.argmax()

        if similarity[0][best_match] > 0.2:
            print("FAQ Chatbot:", responses[best_match])
        else:
            print("FAQ Chatbot: I'm not sure about that. Try asking something else.")

# Run the chatbot
chatbot()
