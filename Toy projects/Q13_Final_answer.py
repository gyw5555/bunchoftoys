# prime sieve thanks to Claude
def primes_up_to(n):
    sieve = [True] * (n + 1)
    sieve[:2] = [False, False]
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            sieve[i*i::i] = [False] * len(sieve[i*i::i])
    return [i for i, is_p in enumerate(sieve) if is_p]
primes = primes_up_to(100)


n = 100
pair_candidates = [(i,j) for i in range(2, n-1) for j in range(i+1, n)]
hat = [x for x in range(2,n)]

# returns distinct summands only
def partitions_of(n):
    partitions = []
    for a in range(2,(n+1)//2):
        b = n - a
        partitions.append((a, b))
    return partitions

# returns distinct factors only
def factorisations_of(n):
    factorisations = []
    for i in range(2, int(n**0.5)+1):
        if n%i == 0:
            j = n//i
            if j != i:
                factorisations.append((i,j))
    return factorisations

# number of factorisations over hat
def num_factorisations_over_hat(n):
    counter = 0
    for a,b in factorisations_of(n):
        if a in hat and b in hat:
            counter += 1
    return counter

# P for Product
def peter_can_identify(P):
    if num_factorisations_over_hat(P)>1:
        return False
    else: 
        return True
    
# S for Sum
def sabrina_can_tell(S):
    for a,b in partitions_of(S):
        if peter_can_identify(a*b):
            return False
    return True

# If sum is greater than 54, then the sum has a partition with a prime >= 53
# Not necessary:
# pair_candidates = [x for x in pair_candidates if x[0]+x[1] <= 54]

pair_candidates = [x for x in pair_candidates if sabrina_can_tell(x[0]+x[1])]
sum_candidates = set([a+b for a,b in pair_candidates])

# =======================================
# SENTENCE no2: given that sabrina_can_tell(sum), peter know. implies: exactly one factorisation ab=p is st. a+b in candidate_sum
def has_unique_candidate_sums(prod):
    counter = 0
    for f in factorisations_of(prod):
        if f[0]+f[1] in sum_candidates:
            counter += 1
    if counter > 1:
        return False
    return True

pair_candidates = [x for x in pair_candidates if has_unique_candidate_sums(x[0]*x[1])]

# ============================================
# SENTENCE no3: only one of the pair_candidates now have a distinct sum

# deliberately left as multiset this time
sum_candidates = [a+b for a,b in pair_candidates]

for a,b in pair_candidates:
    if sum_candidates.count(a+b) == 1:
        print((a,b))
    