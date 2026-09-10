import numpy as np
from qsre.entropy import von_neumann_entropy
from qsre.quantum import bell_phi_plus,partial_trace_two_qubit,apply_local_unitary_two_qubit

def test_bell_local_marginal_is_maximally_mixed():
    rho=bell_phi_plus(); m=partial_trace_two_qubit(rho,1); assert np.allclose(m,np.eye(2)/2); assert abs(von_neumann_entropy(m)-1.0)<1e-9
def test_local_unitary_changes_joint_but_not_remote_marginal():
    rho=bell_phi_plus(); x=np.array([[0,1],[1,0]],dtype=complex); c=apply_local_unitary_two_qubit(rho,x,0); assert not np.allclose(c,rho); assert np.allclose(partial_trace_two_qubit(rho,1),partial_trace_two_qubit(c,1))
