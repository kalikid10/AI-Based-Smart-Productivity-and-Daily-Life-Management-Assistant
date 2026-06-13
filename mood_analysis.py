
from textblob import TextBlob
from database import conn, cursor

def save_mood(text):

    analysis = TextBlob(text)

    polarity = analysis.sentiment.polarity

    if polarity > 0:
        sentiment = "Positive"

    elif polarity < 0:
        sentiment = "Negative"

    else:
        sentiment = "Neutral"

    cursor.execute(
        "INSERT INTO moods (mood_text, sentiment) VALUES (?, ?)",
        (text, sentiment)
    )

    conn.commit()

    return sentiment
