from __future__ import annotations
import argparse,json
from dataclasses import asdict
from .entropy import EntropyLedger
from .experiment import run_temporal_channel_trial
from .model import TemporalAddress,demo_graph
from .trbs import ChannelKind,TemporalPacket,route_packet

def demo()->None:
    g=demo_graph(); traversal=g.reverse_traverse_with_entanglement("B4"); packet=TemporalPacket(ChannelKind.CONTROL,TemporalAddress("A",1),"918-demo","BEACON:TRACE_ORIGIN","BEACON"); routed=route_packet(g,packet,now_index=5); ledger=EntropyLedger(protected=0.8,environment=0.2); ledger.export_from_protected(0.3,"environment","modeled recovery exported entropy"); print(json.dumps({"reverse_traversal":traversal,"temporal_packet":{k:v for k,v in routed.items() if k!="graph"},"entropy_ledger":asdict(ledger),"note":"past-target packets create counterfactual branches in v0.1; no physical backward signalling is assumed"},indent=2))
def main()->None:
    p=argparse.ArgumentParser(prog="qsre"); s=p.add_subparsers(dest="command",required=True); s.add_parser("demo"); t=s.add_parser("trial"); t.add_argument("--mode",choices=["null","synthetic-positive"],default="null"); t.add_argument("--trials",type=int,default=10000); t.add_argument("--seed",type=int,default=918); a=p.parse_args(); demo() if a.command=="demo" else print(json.dumps(asdict(run_temporal_channel_trial(a.trials,a.seed,a.mode)),indent=2))
if __name__=="__main__": main()
