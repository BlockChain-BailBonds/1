from __future__ import annotations

from dataclasses import dataclass, field
from hashlib import sha256
from typing import Any, Iterable
import copy
import json
import uuid


@dataclass(frozen=True)
class TemporalAddress:
    system_id: str
    time_index: int
    branch: str = "main"

    def __str__(self) -> str:
        return f"qsre://{self.system_id}/{self.branch}/t={self.time_index}"


@dataclass
class Event:
    event_id: str
    time_index: int
    systems: tuple[str, ...]
    operation: str
    entropy_bits: float = 0.0
    state_digest: str = ""
    metadata: dict[str, Any] = field(default_factory=dict)
    branch: str = "main"
    dirty: bool = False

    def canonical_digest(self) -> str:
        payload = {"event_id": self.event_id, "time_index": self.time_index, "systems": self.systems, "operation": self.operation, "entropy_bits": self.entropy_bits, "metadata": self.metadata, "branch": self.branch}
        return sha256(json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


@dataclass(frozen=True)
class Edge:
    source: str
    target: str
    kind: str = "causal"
    weight: float = 1.0


class TemporalGraph:
    def __init__(self) -> None:
        self.events: dict[str, Event] = {}
        self.edges: list[Edge] = []

    def add_event(self, event: Event) -> None:
        if event.event_id in self.events:
            raise ValueError(f"duplicate event: {event.event_id}")
        if not event.state_digest:
            event.state_digest = event.canonical_digest()
        self.events[event.event_id] = event

    def add_edge(self, source: str, target: str, kind: str = "causal", weight: float = 1.0) -> None:
        if source not in self.events or target not in self.events:
            raise KeyError("edge endpoints must already exist")
        self.edges.append(Edge(source, target, kind, weight))

    def parents(self, event_id: str, kinds: Iterable[str] = ("causal", "environment")) -> list[str]:
        allowed = set(kinds)
        return [e.source for e in self.edges if e.target == event_id and e.kind in allowed]

    def children(self, event_id: str, kinds: Iterable[str] = ("causal", "environment")) -> list[str]:
        allowed = set(kinds)
        return [e.target for e in self.edges if e.source == event_id and e.kind in allowed]

    def reverse_walk(self, start: str, max_depth: int | None = None) -> list[str]:
        if start not in self.events:
            raise KeyError(start)
        seen, order = set(), []
        stack = [(start, 0)]
        while stack:
            node, depth = stack.pop()
            if node in seen:
                continue
            seen.add(node); order.append(node)
            if max_depth is not None and depth >= max_depth:
                continue
            ps = sorted(self.parents(node), key=lambda x: self.events[x].time_index, reverse=True)
            stack.extend((p, depth + 1) for p in ps)
        return order

    def descendants(self, start: str) -> set[str]:
        seen, stack = set(), [start]
        while stack:
            node = stack.pop()
            for child in self.children(node):
                if child not in seen:
                    seen.add(child); stack.append(child)
        return seen

    def entanglement_closure(self, event_ids: Iterable[str]) -> set[str]:
        closure = set(event_ids)
        changed = True
        while changed:
            changed = False
            for edge in self.edges:
                if edge.kind not in {"entanglement", "correlation"}:
                    continue
                if edge.source in closure and edge.target not in closure:
                    closure.add(edge.target); changed = True
                if edge.target in closure and edge.source not in closure:
                    closure.add(edge.source); changed = True
        return closure

    def reverse_traverse_with_entanglement(self, start: str, max_depth: int | None = None) -> dict[str, Any]:
        causal = self.reverse_walk(start, max_depth=max_depth)
        closure = self.entanglement_closure(causal)
        systems = sorted({s for event_id in closure for s in self.events[event_id].systems})
        return {"causal_events": causal, "expanded_events": sorted(closure), "systems": systems}

    def counterfactual_inject(self, event_id: str, payload: str) -> tuple["TemporalGraph", str]:
        if event_id not in self.events:
            raise KeyError(event_id)
        out = copy.deepcopy(self)
        branch = f"cf-{uuid.uuid4().hex[:10]}"
        affected = {event_id} | out.descendants(event_id)
        for node in affected:
            out.events[node].branch = branch
            out.events[node].dirty = True
        target = out.events[event_id]
        target.metadata = dict(target.metadata)
        target.metadata["counterfactual_payload"] = payload
        target.state_digest = target.canonical_digest()
        return out, branch


def demo_graph() -> TemporalGraph:
    g = TemporalGraph()
    for ev in [Event("A0",0,("A",),"prepare |0>"), Event("A1",1,("A",),"H"), Event("AB2",2,("A","B"),"CNOT: entangle"), Event("B3",3,("B",),"environment coupling",0.25), Event("B4",4,("B",),"measurement",0.40), Event("E3",3,("ENV",),"environment record",0.10)]:
        g.add_event(ev)
    g.add_edge("A0","A1"); g.add_edge("A1","AB2"); g.add_edge("AB2","B3"); g.add_edge("B3","B4"); g.add_edge("B3","E3",kind="environment"); g.add_edge("AB2","E3",kind="entanglement")
    return g
