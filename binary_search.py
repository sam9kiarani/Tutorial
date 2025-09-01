test = {'input':{'cards':[11, 11, 10, 10, 10, 10, 4, 4, 4, 1, 0], 'query': 10}, 'output': 2}
def test_location(cards, query, mid):
    mid_number = cards[mid]
    print("mid:", mid, ",mid_number:", mid_number)
    if mid_number == query:
        if mid - 1 >= 0 and cards[mid -1]==query:
            return 'left'
        else:
            return 'found'
    elif mid_number < query:
        return 'left'
    else:
        return right

def locate_cards(cards, query):
    lo, hi = 0, len(cards) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if results == 'found':
            return mid
        elif results == 'left':
            hi = mid - 1
        elif results == right:
            lo = mid + 1
        results = locate_cards(test['input']['cards'], test['input']['query'], mid)
        print(results)
    return -1
        
        #mid_number = cards[mid]

        #print("lo:", lo, ",hi:", hi, ",mid:", mid, ",mid_number:", mid_number)

        #if mid_number == query:
        #    return mid
        #elif mid_number < query:
        #    hi = mid - 1
        #elif mid_number > query:
        #    lo = mid + 1