import numpy as np
from qsre.quantum import amplitude_damping
from qsre.recovery import petz_recover

def test_petz_preserves_reference_state_under_round_trip():
    sigma=np.eye(2,dtype=complex)/2; ch=amplitude_damping(0.2); recovered=petz_recover(ch,sigma,ch.apply(sigma)); assert np.allclose(recovered,sigma,atol=1e-8); assert abs(np.trace(recovered)-1.0)<1e-9
