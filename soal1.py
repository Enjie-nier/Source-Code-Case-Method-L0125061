"""Pencarian pada larik terurut. Tabel 1-based, fungsi Python 0-based."""
from itertools import combinations_with_replacement

P = [12,19,27,33,41,48,56,62,70,77,85,93]
Q = [2,3,5,6,8,9,11,12,14,15,17,2048]


def interpolation_search(A, K):
    i, j = 0, len(A) - 1
    while i <= j and A[i] <= K <= A[j]:
        if A[i] == A[j]:
            return i if A[i] == K else -1
        mid = i + (j-i)*(K-A[i]) // (A[j]-A[i])
        if A[mid] == K:
            return mid
        if A[mid] < K:
            i = mid + 1
        else:
            j = mid - 1
    return -1


def trace(A, K, interp):
    a = [None] + A
    i, j, rows = 1, len(A), []
    while i <= j:
        if interp:
            if not a[i] <= K <= a[j]:
                break
            m = i if a[i] == a[j] else i+(j-i)*(K-a[i])//(a[j]-a[i])
        else:
            m = (i+j)//2
        rows.append((i,j,m,a[m]))
        if a[m] == K:
            return m, rows
        if a[m] < K:
            i = m+1
        else:
            j = m-1
    return -1, rows


def original_bounded(A, K):
    i, j = 0, len(A)-1
    for _ in range(20):
        if i > j:
            return -1
        mid = i + (j-i)*(K-A[i])//(A[j]-A[i])
        if A[mid] == K:
            return mid
        if A[mid] < K:
            i = mid
        else:
            j = mid-1
    return 'batas 20 langkah'


if __name__ == '__main__':
    for a,k,expected in [(Q,12,'batas 20 langkah'),([3,7],11,'IndexError'),
                         ([7],7,'ZeroDivisionError')]:
        try:
            got = original_bounded(a,k)
        except (IndexError,ZeroDivisionError) as exc:
            got = type(exc).__name__
        print('Asli',a,k,got)
        assert got == expected
    for name,a,k in [('P',P,33),('Q',Q,12)]:
        for mode in [False,True]:
            idx, rows = trace(a,k,mode)
            assert idx == a.index(k)+1 == interpolation_search(a,k)+1
            print(name,'interpolation' if mode else 'binary',rows,'probe',len(rows))
    for name,a,k in [('P',P,33),('Q',Q,12),('P',P,50),('kosong',[],1),
                     ('sama',[7]*3,7),('luar',[3,7],11),('tunggal',[7],7)]:
        got = interpolation_search(a,k)
        expected = a.index(k) if k in a else -1
        print(f'{name} K={k} harapan={expected} aktual={got}')
        assert got == expected
    tests = 0
    for n in range(9):
        for a in combinations_with_replacement(range(5),n):
            for k in range(-1,6):
                pos = interpolation_search(a,k)
                assert (0 <= pos < n and a[pos]==k) if k in a else pos == -1
                tests += 1
    print('PASS',tests,'kombinasi larik dan target')
