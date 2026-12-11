"""Check meaningful numerical and missingness invariants after reproduction."""
from pathlib import Path
import hashlib,json
import numpy as np
import pandas as pd
R=Path(__file__).resolve().parents[1]
s=pd.read_csv(R/'reproducibility/results/measurement_sensitivity.csv').set_index('scenario')
b=s.loc['Original nested arithmetic mean']
assert b['n']==47
assert np.isclose(b.rwanda,0.6785714285714285)
assert np.isclose(b.ssa_median,0.3855820105820105)
u=s.loc['Explicit unknowns treated as missing']
assert u['n']==7 and pd.isna(u.rwanda) and pd.isna(u.gap)
v=s.loc['Unknown and No/Unknown treated as missing']
assert v['n']==5 and pd.isna(v.rwanda)
weights=pd.read_csv(R/'reproducibility/results/effective_weights.csv')
assert len(weights)==24 and np.isclose(weights.effective_weight_in_original_composite.sum(),1)
audit=pd.read_csv(R/'reproducibility/data/25_GTMI_Audit.csv')
assert len(audit)==2970 and (audit.thesis==audit.official).all()
manifest=json.loads((R/'INPUT_SHA256.json').read_text())
for path,digest in manifest.items():
 assert hashlib.sha256((R/path).read_bytes()).hexdigest()==digest,path
print('Passed: baseline, unknown handling, nested weights, GTMI pairs and frozen-input hashes.')
