from __future__ import annotations
from dataclasses import dataclass
import numpy as np
Array = np.ndarray

def dagger(a: Array) -> Array: return np.conjugate(a.T)
def ket0() -> Array: return np.array([[1.0],[0.0]],dtype=complex)
def density(ket: Array) -> Array: return ket @ dagger(ket)
def bell_phi_plus() -> Array:
    ket=np.array([[1.0],[0.0],[0.0],[1.0]],dtype=complex)/np.sqrt(2.0); return density(ket)
def partial_trace_two_qubit(rho: Array, keep: int) -> Array:
    if rho.shape!=(4,4) or keep not in (0,1): raise ValueError("rho must be 4x4 and keep must be 0 or 1")
    r=rho.reshape(2,2,2,2)
    return np.trace(r,axis1=1,axis2=3) if keep==0 else np.trace(r,axis1=0,axis2=2)
def apply_local_unitary_two_qubit(rho: Array,u: Array,target:int)->Array:
    if u.shape!=(2,2): raise ValueError("u must be 2x2")
    i=np.eye(2,dtype=complex); full=np.kron(u,i) if target==0 else np.kron(i,u); return full@rho@dagger(full)
@dataclass(frozen=True)
class KrausChannel:
    kraus: tuple[Array,...]
    def __post_init__(self):
        if not self.kraus: raise ValueError("at least one Kraus operator is required")
        accum=sum((dagger(k)@k for k in self.kraus),np.zeros_like(self.kraus[0],dtype=complex))
        if not np.allclose(accum,np.eye(accum.shape[0]),atol=1e-8): raise ValueError("Kraus operators are not trace preserving")
    def apply(self,rho:Array)->Array: return sum((k@rho@dagger(k) for k in self.kraus),np.zeros_like(rho,dtype=complex))
    def adjoint(self,x:Array)->Array: return sum((dagger(k)@x@k for k in self.kraus),np.zeros_like(x,dtype=complex))
def amplitude_damping(gamma:float)->KrausChannel:
    if not 0.0<=gamma<=1.0: raise ValueError("gamma must be in [0, 1]")
    k0=np.array([[1.0,0.0],[0.0,np.sqrt(1.0-gamma)]],dtype=complex); k1=np.array([[0.0,np.sqrt(gamma)],[0.0,0.0]],dtype=complex)
    return KrausChannel((k0,k1))
