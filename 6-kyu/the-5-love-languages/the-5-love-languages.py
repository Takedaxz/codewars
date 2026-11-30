from preloaded import LOVE_LANGUAGES
​
def love_language(partner, weeks):
    scores = {}
    for lang in LOVE_LANGUAGES:
        scores[lang] = 0
​
    total_days = weeks * 7
​
    for day in range(total_days):
        index = day % 5
        current_lang = LOVE_LANGUAGES[index]
        reply = partner.response(current_lang)
​
        if reply == "positive":
            scores[current_lang] = scores[current_lang] + 1
​
    return max(scores, key=scores.get)