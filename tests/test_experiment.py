from qsre.experiment import run_temporal_channel_trial

def test_null_has_low_information_for_fixed_seed():
    r=run_temporal_channel_trial(20000,918,"null"); assert r.seal_valid; assert r.past_future_mi_bits<0.002; assert r.sham_future_mi_bits<0.002; assert abs(r.past_future_agreement-0.5)<0.02
def test_synthetic_positive_is_detected():
    r=run_temporal_channel_trial(5000,918,"synthetic-positive"); assert r.seal_valid; assert r.past_future_mi_bits>0.95; assert r.past_future_agreement==1.0; assert r.sham_future_mi_bits<0.01
