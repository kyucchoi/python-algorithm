def solution(n):
    digits = ''
    
    while n > 0:
        digits += str(n % 3)
        n //= 3
        
    return int(digits, 3)