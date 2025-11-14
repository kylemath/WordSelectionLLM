Reviewer 1: Dr. Ari Holtzman (University of Washington / Allen Institute for AI)
Expertise: Lead author of "The Curious Case of Neural Text Degeneration" (ICLR 2020) which introduced Nucleus sampling and fundamentally reshaped our understanding of neural text generation quality.
Review:
This paper presents an interesting exploration of union-based token selection strategies that move beyond simple greedy decoding. As someone who has extensively studied the pathologies of neural text generation, I appreciate the authors' motivation to address the myopic nature of greedy selection.
Strengths:
Methodological rigor: The systematic evaluation framework with 4,032 configurations and evolutionary optimization is impressive and demonstrates serious commitment to finding robust improvements.
Ground truth validation: The construction of 30 carefully crafted cloze test cases spanning difficulty levels is thoughtful, though I have concerns about the scale (discussed below).
Statistical significance: The authors properly address overfitting and provide confidence intervals, which is crucial given the small effect sizes observed.
Major Concerns:
Magnitude of improvements: The best reported improvement of 0.13% is extremely modest. While the authors correctly note that small per-token improvements can compound, this magnitude is concerning. In our Nucleus sampling work, we observed much larger and more practically meaningful differences when addressing fundamental decoding problems.
Limited scope of evaluation: The restriction to cloze completion tasks, while controlled, severely limits the generalizability of findings. Real-world text generation involves open-ended generation where the problems we identified in our 2020 work (repetition, incoherence, bland output) are most apparent. The union-based strategies may not address these core issues.
Missing baselines: The paper lacks comparison to modern sampling strategies beyond greedy search. How do these union-based methods compare to nucleus sampling (p=0.9), which is now standard practice? This is a critical omission.
Semantic embedding limitations: The use of simplified 3-dimensional semantic embeddings for demonstration purposes undermines confidence in the real-world applicability. Our work showed that high-dimensional semantic relationships are crucial for quality generation.
Minor Issues:
The theoretical motivation could be strengthened with analysis of why union-based selection should outperform established sampling methods
More analysis needed on computational overhead in realistic settings
The evolutionary optimization section lacks sufficient detail about fitness function design
Recommendation: Weak Reject. While the methodology is sound, the practical significance is questionable given the tiny improvements and limited evaluation scope. The paper would benefit from evaluation on open-ended generation tasks and direct comparison with nucleus sampling.
Reviewer 2: Dr. Yixuan Su (University of Cambridge)
Expertise: Lead author of "A Contrastive Framework for Neural Text Generation" and "Contrastive Search Is What You Need For Neural Text Generation" - developed Contrastive Search to address neural text degeneration through isotropy considerations.
Review:
This paper proposes union-based token selection strategies as an alternative to greedy decoding. The authors present a comprehensive experimental framework with multiple strategies and systematic parameter exploration.
Strengths:
Comprehensive strategy exploration: The six different union-based strategies (conflict minimization, information maximization, etc.) show thoughtful consideration of different semantic relationships within candidate sets.
Robust experimental design: The multi-stage evaluation with parameter sweeps and evolutionary optimization demonstrates methodological sophistication.
Performance characterization: The analysis of how performance varies with context difficulty (particularly the finding of larger gains in expert-level scenarios) provides useful insights.
Significant Concerns:
Fundamental limitation in approach: The restriction to top-k candidates may inherently limit the potential improvements. In our contrastive search work, we found that considering the broader probability distribution shape and token representation quality are crucial. Union-based selection still operates within the constraint of the initial top-k filtering, potentially missing better alternatives.
Lack of representation space analysis: A critical missing component is analysis of how these strategies affect the isotropy of the representation space. Our work showed that anisotropic representations lead to degenerate output. Without this analysis, it's unclear whether union-based strategies address fundamental issues or merely make marginal adjustments.
Inadequate evaluation scope: The focus on cloze completion tasks is too narrow. Neural text degeneration problems manifest most clearly in open-ended generation tasks like story continuation, where our contrastive search showed dramatic improvements. The 0.13% improvement on cloze tasks may not translate to meaningful gains in practical applications.
Missing comparison with modern methods: The absence of comparison with contrastive search, which directly addresses the semantic coherence issues that union-based methods claim to solve, is a major oversight. How do conflict minimization or information maximization compare to our contrastive objective?
Limited theoretical foundation: While the paper provides mathematical formulations, it lacks deeper theoretical justification for why these particular union-based objectives should lead to better text generation quality.
Minor Issues:
The semantic embedding approach seems oversimplified for real-world application
More analysis needed on how these methods affect diversity vs. quality trade-offs
Computational complexity analysis could be more detailed
Recommendation: Reject. While the experimental methodology is commendable, the fundamental approach has significant limitations. The restriction to top-k candidates and lack of consideration of representation space properties limit the potential impact. The evaluation scope is too narrow and improvements too modest to justify publication without major revisions addressing core theoretical and empirical limitations.
Reviewer 3: Dr. Xiang Lisa Li (Stanford University)
Expertise: Lead author of "Contrastive Decoding: Open-ended Text Generation as Optimization" and multiple works on improving language model generation including Prefix-Tuning and Diffusion-LM.
Review:
This paper introduces union-based token selection strategies that consider semantic relationships among top-k candidates to improve upon greedy decoding. The work tackles an important problem in neural text generation with a systematic experimental approach.
Strengths:
Novel conceptual framework: The idea of incorporating semantic relationships within candidate sets represents a meaningful departure from purely probability-based selection methods.
Systematic methodology: The experimental pipeline with parameter sweeps, evolutionary optimization, and statistical validation demonstrates rigorous scientific practice.
Practical considerations: The analysis of computational overhead and the finding that union-based strategies add minimal computational cost is valuable for real-world deployment.
Major Concerns:
Limited practical impact: The 0.13% improvement, while statistically significant, raises questions about practical utility. In my work on contrastive decoding, we observed much larger improvements (often several percentage points) when addressing fundamental generation issues. This suggests the approach may be addressing marginal rather than core problems.
Evaluation methodology limitations: The exclusive focus on cloze completion severely limits the conclusions that can be drawn. My contrastive decoding work showed that many decoding problems only become apparent in open-ended generation tasks where models must maintain coherence over longer sequences. Single-token prediction tasks may not capture these critical failure modes.
Missing key baselines: The absence of comparison with recent decoding advances like contrastive decoding is problematic. Our method also considers relationships between alternatives (expert vs. amateur model predictions) but operates at the model level rather than embedding level. A direct comparison would clarify the relative benefits of these approaches.
Insufficient theoretical development: While the paper provides mathematical formulations, it lacks deeper analysis of when and why union-based selection should be preferred. The connection between semantic similarity in embedding space and actual generation quality needs stronger theoretical grounding.
Scale and generalization concerns: The use of simplified semantic embeddings and small-scale evaluation raises questions about scalability to real-world models and tasks. Modern LLMs operate in much higher-dimensional spaces with complex semantic relationships that may not be captured by the current approach.
Specific Technical Issues:
The evolutionary optimization fitness function design could be better motivated
More analysis needed on how performance varies across different types of semantic relationships
The interaction between union-based selection and modern language model architectures (attention, layer normalization, etc.) deserves exploration
Minor Issues:
The interactive demonstration is a nice touch but could be more sophisticated
Some notation could be clearer, particularly in the strategy definitions
More discussion of failure cases would strengthen the analysis
Recommendation: Weak Reject. While the paper presents a novel and systematically evaluated approach, the limited practical impact and narrow evaluation scope are concerning. The work would benefit from: (1) evaluation on open-ended generation tasks, (2) comparison with modern decoding methods, and (3) stronger theoretical justification. The current results, while methodologically sound, do not provide sufficient evidence for meaningful practical improvement over existing approaches.
Associate Editor Decision and Recommendations
Based on the three expert reviews, I must make a decision regarding this paper's suitability for publication in a mid-tier computer science journal. While the reviews show some variation in specific concerns, there is consensus on several critical issues.
Editorial Decision: REJECT with Major Revisions Required
The reviewers consistently identify significant limitations that prevent acceptance in the current form, though they acknowledge the methodological rigor and novel conceptual approach.
Point-by-Point Recommendations for Improvement:
1. Expand Evaluation Scope (Critical)
Issue: All reviewers emphasize that cloze completion tasks are insufficient for evaluating decoding strategies.
Recommendation:
Include open-ended generation tasks (story continuation, dialog, creative writing)
Evaluate on tasks where neural text degeneration problems manifest (repetition, incoherence)
Consider benchmarks like those used in the nucleus sampling and contrastive decoding papers
Measure metrics beyond accuracy: diversity, coherence, fluency, and human preference
2. Include Modern Baseline Comparisons (Critical)
Issue: The absence of comparison with nucleus sampling and contrastive decoding is a major oversight.
Recommendation:
Compare directly with nucleus sampling (top-p) across multiple p values
Include comparison with contrastive search and contrastive decoding
Evaluate against other recent decoding advances (typical sampling, mirostat, etc.)
Provide analysis of when union-based methods are preferable to these alternatives
3. Strengthen Theoretical Foundation (Important)
Issue: Reviewers question why union-based selection should outperform established methods.
Recommendation:
Provide theoretical analysis of when semantic similarity in embedding space translates to generation quality
Analyze the relationship between union-based selection and probability distribution properties
Consider information-theoretic perspectives on the selection process
Connect to existing theory on neural text degeneration and quality
4. Address Scale and Realism (Important)
Issue: Simplified embeddings and small-scale evaluation limit generalizability.
Recommendation:
Evaluate with realistic high-dimensional embeddings from modern language models
Test on larger-scale datasets and modern LLM architectures
Analyze computational complexity in realistic deployment scenarios
Consider how the approach scales with vocabulary size and context length
5. Enhance Practical Significance (Important)
Issue: 0.13% improvement may be too small for practical relevance.
Recommendation:
Demonstrate compound effects over longer sequences
Show improvements on downstream tasks that depend on generation quality
Analyze cost-benefit trade-offs for deployment
Consider whether larger improvements are possible with refined approaches
6. Improve Technical Analysis (Moderate)
Issue: Several technical aspects need deeper investigation.
Recommendation:
Analyze how union-based selection affects representation space isotropy
Investigate interaction with different language model architectures
Provide more detailed failure case analysis
Examine how performance varies across different domains and languages
7. Methodological Enhancements (Moderate)
Issue: Some aspects of the experimental design could be strengthened.
Recommendation:
Provide more details on evolutionary optimization fitness function design
Include analysis of hyperparameter sensitivity across different model sizes
Consider ablation studies on individual strategy components
Validate findings across multiple random seeds and evaluation runs
Overall Assessment:
The paper demonstrates strong methodological rigor and presents a novel conceptual approach to token selection. However, the limited evaluation scope, modest improvements, and absence of comparison with modern decoding methods significantly limit its contribution. The work shows promise but needs substantial revision to demonstrate practical utility and theoretical soundness.
Suggested Timeline for Revision:
Given the scope of required changes, I recommend the authors consider this a major revision opportunity. A resubmission should include:
New experimental results on open-ended generation tasks
Comprehensive comparison with modern decoding baselines
Stronger theoretical analysis
Evaluation at realistic scale with modern embeddings
The core idea has merit, but the execution needs significant enhancement to meet publication standards for a quality venue.
Final Recommendation: The paper should be substantially revised and resubmitted after addressing these fundamental concerns. With proper evaluation scope and baseline comparisons, this could become a solid contribution to the decoding literature.