def generate_permutations(n):
    '''Generate and print all permutations of the set (1, 2, ..., n) using the algorithm from section 1.11'''
    P = [i for i in range(1, n + 1)]
    iteration_count = 0

    def B(m, i):
        '''Helpful function to determine the index for swapping based on the current values of m and i'''
        if m % 2 == 0 and m > 2:
            if i < m - 1:
                return i
            else:
                return m - 2
        else:
            return m - 1

    def PERM(m):
        '''Recursive function to generate permutations'''
        nonlocal iteration_count
        
        if m == 1:
            iteration_count += 1
            print(f"{iteration_count}: " + " ".join(str(x) for x in P))
        else:
            for i in range(1, m + 1):
                PERM(m - 1)
                if i < m:
                    idx_to_swap = B(m, i) - 1
                    current_m_idx = m - 1
                    P[idx_to_swap], P[current_m_idx] = P[current_m_idx], P[idx_to_swap]

    PERM(n)
    print(f"\nIterations: {iteration_count}")

generate_permutations(4)