def solution(s):
    turns = 0
    zeros = 0
    
    while s != '1':
        ones = s.count('1')
        zeros += len(s) - ones
        s = bin(ones)[2:]
        turns += 1
    
    return [turns, zeros]