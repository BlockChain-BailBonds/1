from qsre.model import demo_graph

def test_reverse_walk_and_entanglement_expansion():
    g=demo_graph(); r=g.reverse_traverse_with_entanglement("B4"); assert r["causal_events"][0]=="B4"; assert "AB2" in r["causal_events"]; assert "E3" in r["expanded_events"]; assert {"A","B","ENV"}.issubset(set(r["systems"]))
def test_counterfactual_marks_descendants_only():
    g=demo_graph(); out,branch=g.counterfactual_inject("AB2","101101"); assert g.events["AB2"].branch=="main"; assert out.events["AB2"].branch==branch; assert out.events["B4"].dirty is True; assert out.events["A0"].dirty is False
