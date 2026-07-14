# 1.Write a function get_simple_interest(principal, rate, time) to calculate and return simple interest based on given principal, rate and time.
def get_simple_interest(principal, rate, time):
    si=(principal * rate * time) / 100
    return si
simplest_interest=get_simple_interest(5, 10, 4)
print(simplest_interest)

