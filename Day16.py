 
def gcd(a: int, b: int) -> int:
    while b != 0:
        a, b = b, a % b
    return a

# Function to compute LCM
def lcm(n: int, m: int) -> int:
    return (n * m) // gcd(n, m)

# ---- Test Cases ----
print(lcm(4, 6))          
print(lcm(5, 10))         
print(lcm(7, 3))          
print(lcm(1, 987654321)) 
print(lcm(123456, 789012))
