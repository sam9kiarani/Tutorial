test = {'input':{'cards':[11, 11, 10, 10, 10, 10, 4, 4, 4, 1, 0], 'query': 1}, 'output': 2}
def locate_cards(cards, query):
    position = 0

    print('cards:', cards)
    print('query:', query)

    while position < len(cards):
        print('position:', position)
        if cards[position] == query:
            return position
        position += 1

        if position == len(cards):
            return f"Oops! {query} not fonud in the list"
    return "Out of range"    
results = locate_cards(test['input']['cards'], test['input']['query'])

print(results)