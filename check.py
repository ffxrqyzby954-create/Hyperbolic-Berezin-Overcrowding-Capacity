"""Finite checks of the spherical expansion and the count-tail sandwich."""
from math import comb, log, exp
def ratio(a,b,n):
    val = 1.0
    for j in range(n):
        val *= (a+j)/(b+j)
    return val
for d in range(2,8):
    for s in (0.25,1/(d-1),1,2):
        a = (d-1)*(1+s)/2
        for m in range(17):
            total = 0.0
            for j in range(m//2+1):
                l = m-2*j
                dim = comb(d+l-1,l) - (comb(d+l-3,l-2) if l>=2 else 0)
                total += dim*ratio(a,d/2,l+j)*ratio(a+1-d/2,1,j)
            assert abs(total/ratio(2*a,1,m)-1)<1e-10
        probs = [exp(-2*j**(1/d)) for j in range(1,41)]
        law = [1.]
        for p in probs:
            law = [a*(1-p)+b*p for a,b in zip(law+[0.],[0.]+law)]
        for n in range(1,26):
            logtail = log(sum(law[n:]))
            lam = probs[n-1]
            assert sum(log(p) for p in probs[:n]) <= logtail+1e-10
            assert logtail <= n*log(lam)+sum(log(1+p/lam) for p in probs)+1e-10
print("Diagonal expansion and finite Bernoulli inequalities passed.")
