# Maintaining Erdős #953

Follow the [OurGoldbachProofs publication standard](https://github.com/OurGoldbachProofs/math-repository-standard) and its [maintenance instructions](https://github.com/OurGoldbachProofs/math-repository-standard/blob/main/skills/math-repository-standard/SKILL.md).

- Keep the English and Chinese summaries aligned. This repository formalizes the lower bound. Credit the upper bound separately.
- Preserve the archived ProofMesh contribution record, the upstream source link and the Apache-2.0 license. Document any change to the proof relative to the archive.
- Keep the public imports in `Results.lean` and audit the main theorem and key dependencies in `Audit.lean`. Run `lake build` and `lake env lean Audit.lean` in a fresh checkout with the pinned dependencies. Check the types and axiom lists before updating verification claims.
- For changes to the example, run `python3 -B -m doctest examples/finite_pattern.py` and check all scales from 0 to 5. Keep finite checks separate from the theorem.
- Update citation and archive links only for published versions. Use OurGoldbachProofs as the author of newly generated papers and credit individual contributions in the acknowledgements and README.
