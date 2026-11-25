def solution(s):
    answer = []
    
    for char in s:
        if answer and answer[-1] == char:
            answer.pop()
        else:
            answer.append(char)
            
    return 1 if not answer else 0