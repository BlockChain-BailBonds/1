from __future__ import annotations
from dataclasses import dataclass,field
import math,numpy as np
from .quantum import Array,dagger

def von_neumann_entropy(rho:Array,base:float=2.0)->float:
    vals=np.linalg.eigvalsh((rho+dagger(rho))/2.0).real; vals=vals[vals>1e-15]
    return 0.0 if len(vals)==0 else float(-sum(p*(math.log(p)/math.log(base)) for p in vals))
@dataclass
class EntropyLedger:
    protected:float=0.0; environment:float=0.0; ancilla:float=0.0; controller:float=0.0; heat_sink:float=0.0; notes:list[str]=field(default_factory=list)
    @property
    def total_accounted(self)->float: return self.protected+self.environment+self.ancilla+self.controller+self.heat_sink
    def export_from_protected(self,amount:float,destination:str,note:str="")->None:
        if amount<0 or amount>self.protected+1e-12: raise ValueError("invalid entropy transfer")
        if destination not in {"environment","ancilla","controller","heat_sink"}: raise ValueError("invalid destination")
        self.protected-=amount; setattr(self,destination,getattr(self,destination)+amount)
        if note: self.notes.append(note)
