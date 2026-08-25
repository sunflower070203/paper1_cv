# Cover Letter

Dear Editors,

I am resubmitting the manuscript "Dual-Pooling Channel Attention for Data-Scarce Industrial Surface Defect Classification" (Ref. PRLETTERS-D-26-01990) for consideration as a regular paper in *Pattern Recognition Letters*. The manuscript has been revised to address the technical check comments; a point-by-point response is uploaded separately.

The two comments from the technical check have been fully addressed: (i) the Authorship Confirmation attachment now contains only the signed confirmation page, and (ii) the manuscript is typeset in the journal's official double-column template (Elsevier elsarticle with the Pattern Recognition Letters style), five pages including references.

The paper studies a practical question that the attention literature has largely left unexamined: how do channel attention modules such as SE and CBAM behave when only tens of labeled images per class are available? I propose a dual-pooling channel attention module (DCA) that aggregates average- and max-pooled channel statistics through two independent MLPs, and evaluate it on the NEU surface defect database under per-class training budgets of 20, 50, 100, and 229 images. The main finding is that the module outperforms SE by 1.85 percentage points on average at 20 images per class (winning on all three seeds), remains competitive with CBAM, and that this advantage narrows monotonically as the data budget grows, disappearing on fully supervised CIFAR-10. The result is a clear, evidence-driven takeaway: attention design should be evaluated under data scarcity, not only on data-abundant benchmarks.

I believe the work fits PRL well: it is a focused, self-contained empirical study with a single transferable conclusion, and it falls squarely within the journal's pattern-recognition scope. All experiments are reproducible; code, model definitions, and figure-generation scripts are publicly available, and the NEU data provenance is documented in the repository. This manuscript has not been published or submitted elsewhere. The research received no specific funding, and the author declares no competing interests.

Thank you for your consideration.

Sincerely,

Hao Sun
Chien-Shiung Wu College, Southeast University
Email: 213254234@seu.edu.cn
