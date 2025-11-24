# OpenNeuro Data Requirements

All analyses in this preprint repository rely on publicly available scans from **OpenNeuro ds003346 (SUDMEX_CONN)**. Only metadata-free statistics are included here; users must download the raw T1-weighted MRI volumes themselves.

## Subject List (v1 Pilot)
- `sub-001`
- `sub-002`
- `sub-003`
- `sub-004`
- `sub-005`

## Expected Directory Layout
```
data/openneuro/
  sub-001/anat/sub-001_T1w.nii.gz
  sub-002/anat/sub-002_T1w.nii.gz
  sub-003/anat/sub-003_T1w.nii.gz
  sub-004/anat/sub-004_T1w.nii.gz
  sub-005/anat/sub-005_T1w.nii.gz
```

## Download Instructions
```bash
# Install openneuro-py (if not already available)
pip install openneuro-py

# Download only the required subjects
openneuro-py download \
  --dataset=ds003346 \
  --include=sub-001 sub-002 sub-003 sub-004 sub-005 \
  --target-dir=data/openneuro
```

Alternatively, download the dataset manually from https://openneuro.org/datasets/ds003346 and place the files under the same structure.

## Notes
- No derivative masks are distributed with the preprint repository.
- Ensure that file names preserve the `sub-xxx` naming used in the benchmarks; scripts assume this convention when pairing outputs.
- The same subject subset is used for all v1 scripts/tests, so keeping the directory layout consistent guarantees reproducibility.
