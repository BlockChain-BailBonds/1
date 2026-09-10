from __future__ import annotations
import numpy as np
from .quantum import Array,KrausChannel,dagger

def unitary_reverse(state:Array,unitary:Array)->Array: return dagger(unitary)@state@unitary
def _sqrt_psd(a:Array)->Array:
    vals,vecs=np.linalg.eigh((a+dagger(a))/2.0); vals=np.clip(vals.real,0.0,None); return (vecs*np.sqrt(vals))@dagger(vecs)
def _inv_sqrt_psd(a:Array,tol:float=1e-12)->Array:
    vals,vecs=np.linalg.eigh((a+dagger(a))/2.0); inv=np.array([1.0/np.sqrt(v) if v>tol else 0.0 for v in vals.real]); return (vecs*inv)@dagger(vecs)
def petz_recover(channel:KrausChannel,sigma:Array,x:Array)->Array:
    es=channel.apply(sigma); left=_sqrt_psd(sigma); middle=_inv_sqrt_psd(es)@x@_inv_sqrt_psd(es); out=left@channel.adjoint(middle)@left; out=(out+dagger(out))/2.0; tr=np.trace(out); return out/tr if abs(tr)>1e-12 else out
