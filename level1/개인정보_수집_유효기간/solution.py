def solution(today, terms, privacies):
    def to_days(date):
        y, m, d = map(int, date.split('.'))
        
        return y * 12 * 28 + m * 28 + d
    
    today_days = to_days(today)
    
    term_months = {}

    for t in terms:
        kind, months = t.split()
        term_months[kind] = int(months)
    
    answer = []

    for i, p in enumerate(privacies, 1):
        date, kind = p.split()
        expire = to_days(date) + term_months[kind] * 28

        if expire <= today_days:
            answer.append(i)
    
    return answer