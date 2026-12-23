"""Corrections to the reconciled text (proofreading/reconciled.md), each checked on the scan.

PROOFREADING: (PDF page, text as reconciled, text as printed). Each old text must occur exactly once on its page.
These are places where all eight readings agree on a wrong reading (Greek letters and subscripts, which no engine
reads, above all in Part IV), and stray marks.
"""

PROOFREADING = [
    # p. -7 (preface): the page number v at the foot
    (7, "\nVv", ""),
    # p. 51: Greek labels (α) (β)
    (65, "when (a) it is", "when (α) it is"),
    # pp. 397–403: the headings (α)–(δ) of the propositional feelings
    (411, "phases: (a) a physical", "phases: (α) a physical"),
    (411, "subjects; and (6)", "subjects; and (β)"),
    (411, "and (y) the conceptual", "and (γ) the conceptual"),
    (411, "ing (8), according", "ing (β), according"),
    (411, "haps (8), some", "haps (δ), some"),
    (411, "heading (a) will be", "heading (α) will be"),
    (411, "heading (8) will be called", "heading (β) will be called"),
    (412, "heading (y), or", "heading (γ), or"),
    (412, "the heading (6).", "the heading (δ)."),
    (412, "heading (8), is irrelevant", "heading (δ), is irrelevant"),
    (412, "under heading (y).", "under heading (γ)."),
    (412, "under heading (6). The", "under heading (δ). The"),
    (413, "heading (6) of the previous", "heading (δ) of the previous"),
    (414, "heading (y), so", "heading (γ), so"),
    (414, "heading (8) is irrelevant", "heading (δ) is irrelevant"),
    (417, "is (a) to arouse", "is (α) to arouse"),
    (417, "proposition, (8) to", "proposition, (β) to"),
    (417, "recognition,’ (y) to", "recognition,’ (γ) to"),
    (417, "feeling,’ (6) to", "feeling,’ (δ) to"),
    # Part IV: Greek letters and subscripts
    (453, "prehensions Q, Q,..., such", "prehensions Q₁ Q₂ . . ., such"),
    (460, "feels Aj, it", "feels A₁, it"),
    (469, "abstractive set 8, when every member of the set a includes",
          "abstractive set β, when every member of the set α includes"),
    (469, "When the set a covers the set 8, each member of\na includes all the members of the convergent tail of 6.",
          "When the set α covers the set β, each member of\nα includes all the members of the convergent tail of β."),
    (469, "arrangement of the set 8. It", "arrangement of the set β. It"),
    (469, "and A, be any member of a, there is some member of 8,\nB, say, which is included in A,, also",
          "and A₁ be any member of α, there is some member of β,\nB₁ say, which is included in A₁, also"),
    (469, "included in B,; also", "included in B₁; also"),
    (469, "some member of 8, B, say, which is included in A », and",
          "some member of β, B₂ say, which is included in A₂, and"),
    (479, "and v be the two different", "and ν be the two different"),
    (479, "to p and y respectively", "to μ and ν respectively"),
    (479, "reference to a. It", "reference to α. It"),
    (479, "other. Q. E. D.", "other. Q.E.D."),
    (519, "not incident in 1, are", "not incident in l, are"),
    (519, "the line J, with", "the line l, with"),
    (519, "parallel to 1 through", "parallel to l through"),
    (519, "not intersecting J, and", "not intersecting l, and"),
    (519, "plane x. Then", "plane π. Then"),
]
