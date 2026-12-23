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
    # The first word of each chapter and section is set in small caps; the readings garble it. Set in ordinary case
    # here (the build sets the opening in small caps again).
    (18, "THIs course", "This course"),
    (20, "Philosopners can", "Philosophers can"),
    (60, "Tue primordial", "The primordial"),
    (76, "Aut human", "All human"),
    (269, "THE pure", "The pure"),
    (420, "‘CoMPARATIVE feelings", "‘Comparative feelings"),
    (447, "THERE are two", "There are two"),
    (505, "THE identification", "The identification"),
    (507, "THE notions", "The notions"),
    (526, "Tue chief", "The chief"),
    # A misprint (see proofreading/book-errors.md): the second section of Chapter IX of Part II, numbered VI
    (302, "SECTION VI", "SECTION II"),
    (163, "Memowr on Quantities in R. S., Trans. 1859", "Memoir on Quantities in R. S., Trans. 1859."),
    # Misprints (see proofreading/book-errors.md)
    (249, "Sinnlickkert", "Sinnlichkeit"),
    (522, "basie uniformity", "basic uniformity"),
    (315, "* 110. 643.", "*110.643."),
    (81, "“Tn the real world", "“In the real world"),
    (96, "“Jdea is", "“Idea is"),
    (214, "“| we may", "“... we may"),
    (226, "Ttalics mine.", "Italics mine."),
    (140, "word 86 € a by", "word δόξα by"),
    (140, "Plato’s 56 € a is", "Plato’s δόξα is"),
    (46, 'Rés Verae', 'Rēs Verae'),
    (210, 'particulars-i. e. rēs verae-as', 'particulars—i.e. rēs verae—as'),
    (268, 'of rés\nvere and', 'of rēs\nverœ and'),
    (268, 'solidarity of rés vere.', 'solidarity of rēs verœ.'),
    (268, 'concrescence of rés vere.', 'concrescence of rēs verœ.'),
    (387, 'as Até,', 'as Atè,'),
    (160, "time and’ place", "time and place"),
]
