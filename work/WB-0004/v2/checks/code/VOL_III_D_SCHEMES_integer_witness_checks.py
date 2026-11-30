#!/usr/bin/env python3
"""Exact witness arithmetic in F_4[t,t^-1,X]; F_2 is its prime subfield.

No third-party dependency. The universal polynomial identities are checked
symbolically. The finite evaluation enumeration is supplementary and is not
a proof of integer-valuedness on all power series.
"""
import argparse, hashlib, itertools, json
from pathlib import Path

def cmul(a, b):
    """F_4=F_2[w]/(w^2+w+1); bits encode the coefficients of 1,w."""
    z = 0
    while b:
        if b & 1:
            z ^= a
        b >>= 1
        a <<= 1
        if a & 4:
            a ^= 7
    return z

def add(*polys):
    out = {}
    for p in polys:
        for mon, c in p.items():
            out[mon] = out.get(mon, 0) ^ c
    return {mon:c for mon,c in out.items() if c}

def mul(a, b):
    out = {}
    for (i,j),c in a.items():
        for (k,l),d in b.items():
            mon=(i+k,j+l)
            out[mon]=out.get(mon,0)^cmul(c,d)
    return {mon:c for mon,c in out.items() if c}

def power(p, n):
    out={(0,0):1}
    while n:
        if n&1:
            out=mul(out,p)
        p=mul(p,p)
        n//=2
    return out

def scale(p, t=0, c=1):
    return {(i,j+t):cmul(a,c) for (i,j),a in p.items() if cmul(a,c)}

def witnesses(x, cusp, cusp_power=4):
    q=scale(add(power(x,2),x),t=-2 if cusp else -1)
    if cusp:
        h2=power(scale(add(q,power(q,2)),t=-1),cusp_power)
        h1=add(q,scale(h2,t=1))
    else:
        h2=add(q,power(q,2))
        h1=add(q,scale(h2,c=2))
    return q,h1,h2

def check_membership(h, cusp):
    assert all(i==0 and j>=0 for i,j in h), 'Negative valuation or unevaluated X'
    if cusp:
        assert h.get((0,1),0)==0, 'Forbidden linear coefficient'
        assert set(h.values())<={1}, 'Value escaped F_2'
    else:
        assert h.get((0,0),0) in (0,1), 'Forbidden F_4 constant'

def identity(x,h1,h2,cusp):
    rhs=add(scale(h1,t=2 if cusp else 1),
            scale(h2,t=3 if cusp else 1,c=1 if cusp else 2))
    assert rhs==add(power(x,2),x), 'Polynomial identity failed'

def run():
    x={(1,0):1}
    for cusp,exponent in ((False,4),(True,2),(True,4)):
        _,h1,h2=witnesses(x,cusp,exponent)
        identity(x,h1,h2,cusp)
    counts={}
    for cusp,qfield,n,exponent,name in ((False,4,5,4,'residue_extension'),
            (True,2,10,2,'cusp_square'),(True,2,10,4,'cusp_fourth_power')):
        count=0
        for coeffs in itertools.product(range(qfield),repeat=n):
            for a in (0,1):
                xx={(0,0):a} if a else {}
                xx.update({(0,j+(2 if cusp else 1)):c for j,c in enumerate(coeffs) if c})
                _,h1,h2=witnesses(xx,cusp,exponent)
                check_membership(h1,cusp);check_membership(h2,cusp)
                identity(xx,h1,h2,cusp)
                count+=1
        counts[name]=count
    q,_,_=witnesses({(0,1):2},False)
    assert q=={(0,0):2,(0,1):3}
    q,_,_=witnesses({(0,3):1},True)
    assert q=={(0,1):1,(0,4):1}
    return {'result':'PASS','arithmetic':'exact F_4 Laurent polynomials; w^2=w+1',
      'symbolic_identities':3,'evaluation_cases':counts,'noninteger_valued_witnesses':2,
      'scope':'Universal identities symbolic; finite evaluations supplement the paper proofs.',
      'program_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output');a=p.parse_args()
    result=run();text=json.dumps(result,indent=2)+'\n'
    if a.output:
        out=Path(a.output);out.parent.mkdir(parents=True,exist_ok=True);out.write_text(text)
    print(text,end='')
