from __future__ import annotations
from dataclasses import dataclass
from enum import Enum
from hashlib import sha256
import hmac,json
from typing import Any
from .model import TemporalAddress,TemporalGraph
class ChannelKind(str,Enum): DATA="DATA"; CONTROL="CONTROL"; SHAM="SHAM"
@dataclass(frozen=True)
class TemporalPacket:
    kind:ChannelKind; target:TemporalAddress; nonce:str; payload:str; opcode:str="WRITE"
    def digest(self)->str:
        raw=json.dumps({"kind":self.kind.value,"target":str(self.target),"nonce":self.nonce,"payload":self.payload,"opcode":self.opcode},sort_keys=True,separators=(",",":")).encode(); return sha256(raw).hexdigest()
@dataclass(frozen=True)
class SealedRecord:
    data:bytes; digest:str
    @classmethod
    def seal(cls,data:bytes)->"SealedRecord": return cls(data=bytes(data),digest=sha256(data).hexdigest())
    def verify(self)->bool: return hmac.compare_digest(self.digest,sha256(self.data).hexdigest())
def route_packet(graph:TemporalGraph,packet:TemporalPacket,now_index:int)->dict[str,Any]:
    if packet.target.time_index>=now_index: return {"mode":"forward","target":str(packet.target),"packet":packet.digest()}
    candidates=[e.event_id for e in graph.events.values() if packet.target.system_id in e.systems and e.time_index==packet.target.time_index]
    if not candidates: raise KeyError(f"no temporal event matches {packet.target}")
    chosen=sorted(candidates)[0]; branched,branch=graph.counterfactual_inject(chosen,packet.payload)
    return {"mode":"counterfactual","target_event":chosen,"branch":branch,"packet":packet.digest(),"graph":branched}
