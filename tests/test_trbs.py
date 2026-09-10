from qsre.model import TemporalAddress,demo_graph
from qsre.trbs import ChannelKind,SealedRecord,TemporalPacket,route_packet

def test_sealed_record_detects_tamper_by_digest():
    seal=SealedRecord.seal(b"past"); assert seal.verify(); assert not SealedRecord(data=b"future",digest=seal.digest).verify()
def test_past_packet_routes_to_counterfactual_branch():
    g=demo_graph(); p=TemporalPacket(ChannelKind.CONTROL,TemporalAddress("A",1),"n","BEACON","BEACON"); r=route_packet(g,p,5); assert r["mode"]=="counterfactual"; assert r["graph"].events[r["target_event"]].dirty is True; assert g.events[r["target_event"]].dirty is False
