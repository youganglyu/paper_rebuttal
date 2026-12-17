**Overall response:**

We sincerely thank all the reviewers for their insightful and valuable comments.

We appreciate the reviewers for agreeing that this paper addresses a practical and timely problem: evaluating web agents on complex, realistic online shopping tasks. In particular, DeepShop evolves real user queries along product attributes, search filters, and sorting preferences into challenging, manually verified tasks on live Amazon, with a fine-grained evaluation framework across the three dimensions. The experimental results reveal substantial headroom for current systems, making DeepShop a challenging and discriminative testbed for future web agents.

**And we thank the great work of all reviewers for recognizing the key aspects of our work:**

* The benchmark studies a practical and timely problem and fills a clear gap in existing shopping and web-agent benchmarks. (Reviewers 2 and 3)
* The fine-grained evaluation framework provides a useful diagnostic view, and the LLM judge shows high agreement with human annotators. (Reviewers 2 and 3)
* The evaluation is comprehensive, covering RAG, web agents, and commercial deep research systems, and the detailed error analysis identifies meaningful failure modes. (All Reviewers)
* The paper is well-written, and the open-sourced data and code will benefit the community. (Reviewers 1 and 3)

**To address the reviewers' concerns, we have clarified the benchmark design and conducted several new experiments:**

* To examine whether DeepShop is saturated, we further include the latest LLMs (GPT-5 and o3) as web agents.
* To report full-benchmark results, we further evaluate both commercial deep research systems on all 150 queries via their newly available APIs.
* To validate the diversity and realism of the evolved queries, we conduct lexical, semantic, and constraint-type analyses, and further clarify that every constraint maps to real Amazon website functionality.
* To verify the reliability of the results, we present significance analysis and run-to-run variance, analyze the benchmark's discriminative ability across scale and difficulty, and further clarify the human validation of the GPT-4o evaluator.
* To address the dynamics of live websites, a trade-off shared by all online benchmarks, we further clarify that task completion is judged from the screenshots and actions saved during each run, so past results remain verifiable, and include a long-term maintenance plan to keep tasks solvable.

Next, we address each reviewer's specific concerns in detail.





**Reviewer1 (reject)**

● **Q1**: This benchmark is only synthesized from 50 seed queries. Even though the authors tried to expand it with diversity prompting, there is no lexical or semantic validation on the diversity of the benchmark

● **Q2**: The benchmark itself is constructed in a simple way with queries augmented by constraint. It may already get saturated by latest LLM system. However this paper only reported few legacy models' results.

● **Q3**: it is unclear how reliable of this benchmark. Given the small data size and potential variance from search engine and LLM inference, the results may vary and it is unclear if people should trust the results when the metric differ by 5% \~ 10%.

● **Q4**: In Appendix B.2, the author mentioned deep search agents were only evaluated on 30 sampled queries where are far less than the whole set. It is unfair to put deep research agents and other baselines in a same table since they are evaluated on a different set of problems.

**Response:**  
We appreciate your time and effort in reviewing this paper and providing these insightful comments. We respond as follows:

**1\. Lexical and semantic diversity validation of DeepShop**  
Thanks for the suggestion. To address this concern, we validate the diversity of the benchmark at both the lexical and semantic levels.

**Semantic diversity.** Following WebVoyager \[1\], we use `all-mpnet-base-v2` to compute pairwise semantic similarity among all 150 queries: **97.64% of query pairs have a similarity below 0.6**. The results indicate the benchmark has low semantic redundancy.

**Lexical diversity.** We also compute pairwise word-level overlap (Jaccard similarity) among the 150 queries. **The mean lexical overlap is only 0.17**, close to that of the 50 real-user seed queries (0.13), i.e., the evolved queries are almost as distinct as independently collected real queries.

We will add both analyses to Section 3.5 of the revised paper and release the diversity-analysis scripts together with the benchmark.

**2\. Evaluation with the latest LLM systems**  
Thanks for the suggestion. To test whether the latest systems saturate DeepShop, we evaluate the latest reasoning models as web agents. Following the setup of prior work \[1–3\], we evaluate GPT-5 and o3 under the same agent scaffold as GPT-4o. Both clearly outperform GPT-4o (16.0% task success), yet **GPT-5 reaches only 48.6% and o3 only 49.3%, still fewer than half of the tasks**. These results show that DeepShop can distinguish the latest systems and is far from saturated. We will add these results and the corresponding settings to Section 5.1 of the revised paper.

**3\. Reliability of the DeepShop evaluation**  
Thanks for the feedback. To address this concern, we add pairwise significance tests for all system pairs, measure the run-to-run variance, and clarify the benchmark scale and the evaluator reliability.

**(a) Statistical significance.** Appendix B.3 already reports paired t-tests on the 150 task-level outcomes: Browser Use significantly outperforms Simple RAG and all web-agent baselines (p \< 0.05). We have now extended this analysis to all system pairs. All systems share the same 150 tasks, so paired tests control for task difficulty. **Even the 5.33-point gap between WebVoyager and SeeAct is significant (p \< 0.05), and every larger gap in Table 2 is significant as well.** Differences at the 5%–10% level are therefore reliably detectable on DeepShop.

**(b) Inference variance.** All web agents use the same model (`gpt-4o-2024-08-06`) and the same 15-step budget. The GPT-4o evaluator runs with temperature 0 (Appendix D). **To measure the remaining run-to-run variance, we ran WebVoyager three times: the standard deviation of task success is ±2.31 points**. The 5%–10% differences the reviewer refers to are 2–4× this variation. The reported differences are therefore not caused by inference randomness.

**(c) Benchmark scale.** We acknowledge this trade-off: every task is manually executed and verified on live Amazon, which bounds the practical scale. Leading benchmarks adopt similar scales for the same reason (DeepResearch Bench: 100 \[5\]; Mind2Web-Live: 104 \[4\]; Mind2Web 2: 130 \[6\]). As shown in (a), 150 paired tasks already suffice to detect differences at the 5-point level.

**(d) Evaluator reliability.** Following WebVoyager \[1\], we validate the GPT-4o evaluator against humans: each sampled run is judged by at least two annotators, and a third resolves disagreements. **Inter-annotator Cohen's kappa is 0.82, and GPT-4o–human agreement is 80%–86%.** Amazon content may change over time, but DeepShop does not use static product answers: the fixed task requirements are judged from the action history and screenshots captured during each run.

We will add the complete pairwise significance analysis with 95% confidence intervals and the variance measurements to the revised appendix.

**4\. Evaluation of commercial deep research systems**  
We acknowledge that evaluating the commercial deep research systems on only 30 queries limited the fairness of the original comparison. At that time, neither system provided an API for large-scale evaluation, so we used a stratified subset of 30 queries.

To address this concern, we evaluate both systems on all 150 DeepShop queries through their newly available APIs (`deep-research-preview-04-2026` for Gemini; `o3-deep-research` for OpenAI). The newer systems score higher than the originally evaluated versions, but task success remains limited. These full-benchmark results confirm the original conclusion: current systems still struggle to satisfy all task requirements at once. We will update Table 2 in the revised paper so that **every system is reported on the same 150 queries**.

| Method               | Product attribute | Search filter | Sorting preference | Task success |
| -------------------- | ----------------- | ------------- | ------------------ | ------------ |
| Gemini Deep Research | 76.67%            | 67.16%        | 76.14%             | **53.33%**   |
| OpenAI Deep Research | 76.00%            | 61.94%        | 75.00%             | **46.00%**   |

\[1\] WebVoyager: Building an End-to-End Web Agent with Large Multimodal Models. ACL 2024\.
\[2\] OpenWebRL: Demystifying Online Multi-turn Reinforcement Learning for Visual Web Agents. Microsoft 2026\.
\[3\] Fara-7B: An Efficient Agentic Model for Computer Use. Microsoft 2025\.
\[4\] WebCanvas: Benchmarking Web Agents in Online Environments. Agentic Markets @ ICML 2024\.
\[5\] DeepResearch Bench: A Comprehensive Benchmark for Deep Research Agents. ICLR 2026\.
\[6\] Mind2Web 2: Evaluating Agentic Search with Agent-as-a-Judge. NeurIPS 2025.





**Reviewer2 (weak accept)**

● **Q1**: LLM-based construction is relatively simple. DeepShop starts from only 50 seed queries and mainly relies on GPT-4o to expand query diversity and complexity, making the data construction process less convincing.

● **Q2**: The realism of generated queries is unclear. The added attributes, filters, and sorting preferences are controlled but may not fully reflect naturally occurring shopping intents.

● **Q3**: The evaluation is not fully comparable. Commercial deep research systems are reported with web agents in the main table, but they are evaluated on only 30 sampled queries, weakening the fairness of comparison.

● **Q4**: Evaluator reliability and reproducibility remain concerns. GPT-4o-based evaluation is only partially validated, and live Amazon pages may change over time, making results harder to reproduce

**Response:**  
We sincerely thank the reviewer for the valuable suggestions. Below is a summary of our responses:

**1\. Regarding the reliability of LLM-based data construction**  
Thank you for the feedback. To address this concern, we clarify the construction pipeline and add quantitative diversity and complexity analyses.

**(a) Construction pipeline.** GPT-4o only produces candidate queries. The 50 seed queries are real user queries from existing benchmarks \[1,4\]. We evolve each seed along three defined dimensions (product attributes, search filters, and sorting preferences), following prior work \[1–4\]. This structure enables dimension-level evaluation: every added constraint belongs to a known dimension, so we can trace system failures to specific capabilities.

**(b) Human verification.** **Every one of the 150 tasks is manually executed on live Amazon.** Annotators confirm that the intent is coherent, the constraints can be satisfied, and the task can be completed. Tasks that fail any check are rewritten or discarded. As Mind2Web 2 \[5\] observes, the bottleneck of benchmark construction is manual refinement and validation, not candidate generation.

**(c) Diversity analysis.** Following WebVoyager \[1\], for semantic similarity, we use `all-mpnet-base-v2` to compute pairwise semantic similarity among all 150 queries: **97.64% of query pairs have a similarity below 0.6**, showing low semantic redundancy. **At the lexical level, the mean pairwise word overlap (Jaccard) is only 0.17**. Together with the balanced allocation of 30 tasks per category, these results verify diversity at the semantic, lexical, and category levels.

**(d) Complexity analysis.** Compared to the seeds, constraints increase on all three dimensions, and **the average number of constraints per query rises from 3.61 to 6.24** (Appendix A, Table 3). Evolution thus substantially raises task difficulty.

We will add these analyses and pipeline details to Section 3.5 of the revised paper.

**2\. Regarding the realism of generated queries**  
Thank you for the feedback. To address this concern, we clarify the design objective and the sources of realism in each task.

**(a) Design objective.** DeepShop does not aim to reproduce the distribution of natural shopping queries, which are mostly short and simple. It deliberately targets **complex, multi-constraint tasks**, which are exactly what web agents and deep research systems are built for.

**(b) Sources of realism.** The combination of constraints is controlled, but each constraint itself is real: every added attribute, filter, or sorting preference maps to functionality that **Amazon already exposes to shoppers**, so it reflects a need real users can express and act on. In addition, human annotators rewrite unnatural tasks during the verification described in Response 1(b). We will clarify this rationale in Section 3.5 of the revised paper.

**3\. Evaluation of commercial deep research systems**  
We acknowledge that evaluating the commercial deep research systems on only 30 queries limited the fairness of the original comparison. At that time, neither system provided an API for large-scale evaluation, so we used a stratified subset of 30 queries.

To address this concern, we now evaluate both systems on all 150 DeepShop queries through their newly available APIs (`deep-research-preview-04-2026` for Gemini; `o3-deep-research` for OpenAI). The newer systems score higher than before, but task success remains limited. These results confirm the original conclusion: current systems still struggle to satisfy all task requirements at once. We will update Table 2 in the revised paper so that **every system is reported on the same 150 queries**.

| Method               | Product attribute | Search filter | Sorting preference | Task success |
| -------------------- | ----------------- | ------------- | ------------------ | ------------ |
| Gemini Deep Research | 76.67%            | 67.16%        | 76.14%             | **53.33%**   |
| OpenAI Deep Research | 76.00%            | 61.94%        | 75.00%             | **46.00%**   |

**4\. LLM-based evaluation reliability and reproducibility**  
Thank you for the feedback. To address the two concerns, we report the human validation of the GPT-4o evaluator and explain how the evaluation stays valid as Amazon content changes.

**(a) Evaluator reliability.** Following WebVoyager \[1\], we validate the GPT-4o evaluator against humans: each sampled run is judged by at least two annotators, and a third resolves disagreements. **Inter-annotator Cohen's kappa is 0.82, and GPT-4o–human agreement is 84% on product attributes, 80% on search filters, 82% on sorting preferences, and 86% on overall task success**. We will release all evaluation prompts, scripts, and human-validation annotations.

**(b) Reproducibility under website changes.** Amazon content changes over time. This is an inherent property of all live-web benchmarks (WebVoyager \[1\], WebCanvas \[4\], Mind2Web 2 \[5\]) and reflects a deliberate trade-off in favor of the online setting. DeepShop stays robust in two ways:

**Decay-resistant design.** Task requirements are fixed, while the products that satisfy them may change. The evaluator judges each run from the **action history and screenshots captured during that run**, following Mind2Web 2 \[5\]. Page changes therefore do not invalidate the evaluation, and every result can be re-checked from the recorded trajectories.

**Long-term maintenance plan.** Following the maintenance practice of existing online benchmarks \[4\], we will **periodically re-evaluate all tasks** on live Amazon, repair or replace tasks that become unsatisfiable, and update the results accordingly. We will add this plan to the revised paper.



\[1\] Webvoyager: Building an end-to-end web agent with large multimodal models. ACL 2024\.  
\[2\]  Openwebvoyager: Building multimodal web agents via iterative real-world exploration, feedback and optimization. ACL 2025\. 
\[3\] WEBLINX: real-world website navigation with multi-turn dialogue. ICML 2024\.  
\[4\] WebCanvas: Benchmarking Web Agents in Online Environments. Agentic Markets @ ICML 2024\.  
\[5\] Mind2Web 2: Evaluating Agentic Search with Agent-as-a-Judge. NeurIPS 2025\.







**Reviewer3 (accept)**  
● **Q1**: long-term fragility/instability of the benchmark: Both the available product's on Amazon and the Amazon website itself evolve over time. Benchmark queries that are answerable today may become unsatisfiable if products become unavailable or refinements and product attributes change. While somewhat an unavoidable issue for any online benchmark, the paper lacks a concrete maintenance or versioning plan to ensure dataset validity and comparability of results over time.  
● **Q2**: Dataset size: Both the seed data (50 queries) and the final benchmark (150 queries) are small. Given there are five product domains, three evolution dimensions, and multiple complexity levels, this may be insufficient to cover the diversity of user intents or to achieve statistical significance when reporting metrics on subsets.  
● **Q3**: Diversity of evolution process: The complexity evolution prompts for each dimension give GPT-4o complete freedom to select what constraint to apply. Thus it is unclear diversity in the refinements/contraints/attributes is guaranteed (e.g., it may always select a common pattern like adding "minimum rating" as a filter). This concern is amplified by the small dataset size.  
● **Q4**:  Limitations of Task Success metric: The task success should perhaps be redefined to provide partial credit based on how many of the constraints are satisfied otherwise this metric can be hard to interpret in isolation. For example, both deep research systems significantly outperform Browser Use on individual dimensions, yet they all achieve \~30% task success.  
● **Q5**:  Some additional minor comments are that it may be good to provide a sense of the "ceiling" performance on the benchmark, perhaps by baselining human performance. Also, for the web agent baselines, consider whether using gpt-4o as the model powering the agent and the evaluator results in any bias in the metrics.

● **Q6**:  Realisticness / Naturalness of the evolved queries: After multiple rounds of complexity evolution, the queries may no longer be realistic. Take the example from Figure 1: "Find the Apple iPhone 15, specifically the 128GB model in black, sorted by lowest price, with customer ratings above 4.5 stars and at least 1000 reviews, ensuring free delivery and return options." Real users rarely articulate such fully-specified queries in a single turn. Instead, many of these constraints are likely to be implicit constraints that agents must elicit through interaction. The paper calls out the lack of multi-turn dialog as a limitation, but does not reflect on how the evolved single-turn queries compare to real complex human queries or evaluate their naturalness.

**Response:**  
We thank the reviewer for the very detailed comments, our reply can be summarized as the following:

**1\. Long-term maintenance of DeepShop**  
Thank you for the suggestion. We agree that changing content and interfaces are an inherent property of **all live-web benchmarks** (WebVoyager \[1\], WebCanvas \[2\], Mind2Web 2 \[3\]). It reflects a deliberate trade-off: to evaluate agents in a challenging, real online environment. We mitigate this issue in two ways.

**(a) Decay-resistant design.** The evolved constraints target stable Amazon functionality (search filters, sort options, and attribute categories). Success is judged from the **action history and screenshots captured during each run** rather than static gold answers, following Mind2Web 2 \[3\]. Reported results therefore remain verifiable even as Amazon content changes.

**(b) Long-term maintenance plan.** Following the maintenance practice of existing online benchmarks \[2\], we will **periodically re-evaluate all tasks** on live Amazon, repair or replace tasks that become unsatisfiable, and update the results accordingly. Each update is released as a versioned snapshot with a changelog, and reported results are tagged with the benchmark version. Because our pipeline is LLM-automated up to the final human verification, generating replacement tasks with matched category and difficulty is low-cost. We will add this plan to the revised paper.

**2\. Dataset size**  
Thank you for the feedback. We acknowledge this trade-off: every task is manually executed and verified on live Amazon, which bounds the practical scale. Leading benchmarks adopt similar scales for the same reason (DeepResearch Bench: 100 \[4\]; Mind2Web-Live: 104 \[2\]; Mind2Web 2: 130 \[3\]).

**(a) Coverage.** The 150 tasks are evenly allocated (30 per domain), and their diversity is quantitatively validated: **97.64% of query pairs have semantic similarity (`all-mpnet-base-v2`) below 0.6, and the mean lexical overlap (Jaccard) is only 0.17**. The primary goal of DeepShop is end-to-end evaluation of overall shopping-agent capability, and we hope it also inspires future domain-specific benchmarks where deeper within-domain analysis is needed.

**(b) Statistical significance.** On the full set, **paired t-tests on the 150 task-level outcomes show that even the 5.33-point gap between WebVoyager and SeeAct is significant (p \< 0.05)**. Subset metrics (per domain or per difficulty) are reported as diagnostic breakdowns, and all main conclusions are drawn from full-set comparisons only. We will state this explicitly in the revised paper.

**3\. Diversity of the evolution process**  
Thank you for the question. To address this concern, we classify all constraints of the 150 tasks into fine-grained types (e.g., "rated ≥ 4.5 stars", "free shipping", "price under $X") and report the most frequent type within each dimension:

| Dimension          | Fine-grained types | Most frequent type       |
| ------------------ | :----------------: | ------------------------ |
| Product attribute  |         18         | brand/model (14%)        |
| Search filter      |         17         | rating ≥ 4.5 stars (19%) |
| Sorting preference |         14         | highest-rated (22%)      |

The pattern the reviewer worries about, a minimum-rating filter, is indeed the most frequent filter type, yet it accounts for only 19% of the filter constraints rather than dominating them. **Still, no single type dominates any dimension: the most frequent fine-grained type accounts for at most 22%, and each dimension spans 14–18 distinct types.** GPT-4o's freedom in the evolution therefore does not collapse into a common pattern. We will add the full constraint-type distribution to the appendix of the revised paper.

**4\. Task Success metric and partial credit**  
Thank you for the suggestion. We would like to clarify that DeepShop already reports category-level partial credit: the **three dimension-level scores** in Table 2 measure how well each system satisfies each category of constraints, while task success measures whether all requirements are satisfied jointly. The two levels are deliberately complementary:

**(a) Relation to the key finding.** The gap the reviewer observes is exactly the paper's key finding: deep research systems score high on individual dimensions yet much lower on task success, because current systems satisfy individual constraints but fail to satisfy them jointly (Section 5). Reporting only partial credit would hide this failure mode.

**(b) Discriminative power of task success.** Partial credit alone would conflate systems: **SeeAct (31.6) and Browser Use (33.7) have nearly identical average dimension scores, yet Browser Use achieves 32.0% task success while SeeAct achieves only 10.7%**. In real shopping, violating any hard constraint (e.g., budget or color) fails the user, so the strict metric reflects end-to-end reliability.

Following the reviewer's suggestion and the practice of Mind2Web 2 \[3\], which reports partial completion alongside success rate, we will add a task-level partial-credit metric (the fraction of satisfied constraints per task) to Table 2 of the revised paper.

**5\. Human performance and GPT-4o evaluator**  
Thank you for the suggestions. To address the two points, we clarify the task solvability and the evaluator design.

**(a) Human performance.** During construction, **every DeepShop task is manually executed and verified to be completable on live Amazon**, so the reported headroom reflects real capability gaps rather than unsolvable tasks. 

**(b) GPT-4o evaluator.** The reliability of the GPT-4o evaluator is validated against human judgment (inter-annotator Cohen's kappa 0.82; GPT-4o–human agreement 80%–86%). More importantly, **following previous work [1,2],** **the evaluator judges task completion from** **objective webpage screenshots and action histories** (e.g., whether the selected product satisfies each constraint), rather than rating model-generated text, where same-model preference bias typically arises. The metrics are therefore robust to sharing the backbone model.

**6\. Naturalness of the evolved single-turn queries**  
Thank you for the thoughtful comment. To address this concern, we clarify the sources of naturalness and the rationale of the single-turn design.

**(a) Naturalness of the constraints.** DeepShop deliberately targets complex, multi-constraint shopping intents, which are exactly what web agents and deep research systems are built for, so the evolved queries are denser than typical short queries by design. **While the combination of constraints is controlled, each constraint itself is real: every added attribute, filter, or sorting preference maps to product information and functionality that Amazon already exposes to shoppers**, so it reflects a need real users can express and act on through the site's own interface. In addition, human annotators rewrite unnatural queries during the manual verification described above.

**(b) Single-turn design is a deliberate evaluation choice.** We agree that in real usage many constraints emerge gradually through interaction; however, **evaluating query clarification in multi-turn dialogue is a goal orthogonal to ours**. DeepShop aims to evaluate web agents on complex shopping tasks in the live online environment, so each query directly presents the user's full complex need in a single turn. This keeps the evaluation objective and reproducible, and follows the single-turn instruction format of existing web-agent benchmarks \[1,2,3\]. Multi-turn interaction is an important complementary direction, and we will expand this discussion in the revised paper.

\[1\] WebVoyager: Building an End-to-End Web Agent with Large Multimodal Models. ACL 2024\.  
\[2\] WebCanvas: Benchmarking Web Agents in Online Environments. Agentic Markets @ ICML 2024\.  
\[3\] Mind2Web 2: Evaluating Agentic Search with Agent-as-a-Judge. NeurIPS 2025\.  
\[4\] DeepResearch Bench: A Comprehensive Benchmark for Deep Research Agents. ICLR 2026\.
