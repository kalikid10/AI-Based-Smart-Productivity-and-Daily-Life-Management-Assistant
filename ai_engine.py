from textblob import TextBlob

def analyze_mood(text):
    analysis = TextBlob(text)

    if analysis.sentiment.polarity > 0:
        return "Positive 😊"

    elif analysis.sentiment.polarity < 0:
        return "Negative 😔"

    else:
        return "Neutral 😐"

def productivity_suggestion(task_count):

    if task_count > 5:
        return "You have many tasks today. Start early."

    elif task_count > 2:
        return "Manage your tasks carefully."

    else:
        return "Your workload is manageable."
