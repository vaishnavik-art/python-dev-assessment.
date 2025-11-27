def filter_and_sort_evens(numbers):
    evens = []
    for n in numbers:
        if n % 2 == 0:
            evens.append(n)
    evens.sort()
    return evens


def count_character_frequency(text):
    text = text.lower()
    result = {}
    for ch in text:
        if ch in result:
            result[ch] += 1
        else:
            result[ch] = 1
    return result