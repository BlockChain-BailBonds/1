from __future__ import annotations
from dataclasses import dataclass
import math,random
from typing import Iterable
from .trbs import SealedRecord

def _mutual_information_binary(xs:Iterable[int],ys:Iterable[int])->float:
    x,y=list(xs),list(ys)
    if len(x)!=len(y) or not x: raise ValueError("equal non-empty sequences required")
    n=len(x); joint=[[0,0],[0,0]]; cx=[0,0]; cy=[0,0]
    for a,b in zip(x,y): joint[a][b]+=1; cx[a]+=1; cy[b]+=1
    mi=0.0
    for a in (0,1):
        for b in (0,1):
            if joint[a][b]:
                pxy=joint[a][b]/n; px=cx[a]/n; py=cy[b]/n; mi+=pxy*math.log2(pxy/(px*py))
    return mi
@dataclass(frozen=True)
class TrialResult:
    trials:int; mode:str; past_future_mi_bits:float; sham_future_mi_bits:float; past_future_agreement:float; sham_future_agreement:float; sealed_digest:str; seal_valid:bool
def run_temporal_channel_trial(trials:int=10000,seed:int=918,mode:str="null")->TrialResult:
    if trials<100: raise ValueError("use at least 100 trials")
    if mode not in {"null","synthetic-positive"}: raise ValueError("mode must be 'null' or 'synthetic-positive'")
    rng=random.Random(seed); independent_past=[rng.getrandbits(1) for _ in range(trials)]; sham=[rng.getrandbits(1) for _ in range(trials)]; latent=[rng.getrandbits(1) for _ in range(trials)] if mode=="synthetic-positive" else None; past=latent[:] if latent is not None else independent_past; seal=SealedRecord.seal(bytes(past)); future=latent[:] if latent is not None else [rng.getrandbits(1) for _ in range(trials)]
    return TrialResult(trials,mode,_mutual_information_binary(past,future),_mutual_information_binary(sham,future),sum(a==b for a,b in zip(past,future))/trials,sum(a==b for a,b in zip(sham,future))/trials,seal.digest,seal.verify())
