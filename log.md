# Work record

* Read the planar question, Wu's three-setting result and the four-by-four facet background. Focused on the first unresolved list size and kept the opposite list unrestricted.
* Split columns along sign chambers. A rank test on the split forms alone could miss vertices. Added a check of every compatible signed recombination before excluding any form. Reproduced the six surviving split forms using exact elimination.
* Tested trial inequalities with numerical optimization in NumPy and SciPy. These experiments guided case selection and do not enter the proof. A pair of orthogonal frames gives the estimates for B and E. A second implementation with a different scale reproduced the finite checks for these cases.
* Used transformed tangent intersections at an optimizer for A, C and D. Subdivided all quadrants at 81 axis ratios. The end interval next to zero required a separate argument tracking the loss from opposite entries of zero-sum columns.
* Checked the sign table, the two scalar estimates and the arithmetic sizes independently. Clarified the Frobenius norm terminology and corrected a comment about the exact dyadic correction. Rebuilt and reran the supplied programs. The recorded counts and hashes are included in [selected tool excerpts](trace/steps.json).
* The unrestricted conjecture remains open here. A next test would be to determine whether the split-form reduction and the estimates on extreme axis ratios can be extended to five settings.
