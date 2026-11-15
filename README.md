# Awesome AIVM Papers

**English** | [简体中文](README.zh-CN.md)

A curated collection of papers, tutorials, and learning resources for AI and virtual metabolism. This collection is a work in progress; readers are welcome to suggest resources through Issues or Pull Requests.

**[Explore the research dashboard](https://zhang-lecheng.github.io/awesome-aivm-papers/)** · [Selection methodology (Chinese)](METHODOLOGY.md) · [Contribution guide (Chinese)](CONTRIBUTING.md)

The library currently contains **37 papers**. Foundational resources are maintained over time; recent literature is updated every **Sunday at 09:00, Asia/Shanghai**, by DeepSeek Harness using `westlake/deepseek-flash`.

Topics include metabolic network reconstruction, enzyme-constrained models, enzyme kinetic prediction, omics-to-flux inference, neural-mechanistic integration, and single-cell metabolism. AIVM is used here as an organizing theme; individual papers may use different terminology.

## Suggested reading path

1. **Understand constraints and fluxes.** Start with FBA mass balance, reaction bounds, and objective functions; then try COBRApy. Start with: FBA, COBRApy, COBRA Toolbox 3.0.
2. **Read a metabolic network.** Compare yeast, human, and automatically reconstructed models; learn how genes, reactions, and metabolites connect. Start with: Yeast9, Human1, Recon3D, CarveMe, MEMOTE.
3. **Add enzyme capacity and kinetics.** Learn how enzyme abundance and kcat constrain flux, then study AI parameter prediction and systems-level optimization. Start with: GECKO, DLKcat, UniKP, EnzymeTuning.
4. **Connect data and mechanisms.** Compare supervised omics-to-flux learning with approaches that combine neural networks and constraint-based optimization. Start with: Omics-to-flux supervised learning; neural-mechanistic hybrid models.
5. **Study cell states and experiments.** Compare single-cell metabolic inference with measured evidence and ask whether inferred differences can guide interventions. Start with: scFEA, Compass, METAFlux, SCOOTI.

## This week

Latest issue: [2026-11-15](weekly/2026-11-15.md) (Chinese).

This issue covers 2026-11-05 to 2026-11-15: three days of overlap from the last successful run on 2026-11-08, returning 29 candidates. All three Europe PMC queries returned complete results without truncation, while arXiv failed again with HTTP 429 rate limiting, so no new arXiv preprints entered this week's candidates; that is a retrieval failure, not evidence that no new preprints exist. Candidates are dominated by tumour metabolism, plant biology and clinical immunometabolism, and only five are directly relevant. The most useful item is kinGEMs, which feeds deep-learning predicted kcat values together with their uncertainty into enzyme-constrained models and then retunes them by simulated annealing, cutting median flux variability roughly 94-fold relative to the baseline GEM and using measured 13C MFA flux ranges to check whether the contracted solution space is genuinely closer to reality. Crucially, the authors note that prior benchmarks evaluated kcat correlation in isolation without testing how prediction error propagates to growth and flux, which is precisely the evaluation blind spot that kept ecGEMs from spreading. A second paper resolves iModulons in Clostridium thermocellum from 223 RNA-seq samples and uses FBA to propose a redox-mediated coupling between sulfate assimilation and ethanol production, but its predictive support rests on leave-one-out cross-validated R² of about 0.51 with no mutant experiments yet. The SABIO-RK 2027 update and two further items were available only as abstracts and are downgraded to the watch list. No new model reconstruction this week provides independent isotope-tracing flux validation.

## Perspectives and reviews

- **Metabolic pathway reconstruction framework** — [Artificial intelligence revolutionizes cellular metabolic pathway reconstruction](https://doi.org/10.1016/j.tibs.2026.01.003). Trends in biochemical sciences, 2026.
  The article discusses combining retrosynthetic planning with biological constraints to reconstruct biologically feasible metabolic pathways. It connects pathway-level and systems-level modeling and considers how large language models might contribute to understanding, designing, evaluating, and optimizing metabolic networks.
  - Why read: Understand AI for metabolism from both pathway design and systems constraints.
  - Reading note: This is a conceptual framework. The effectiveness of individual approaches depends on their corresponding modeling and experimental results.

- **AI Virtual Cell** — [How to build the virtual cell with artificial intelligence: Priorities and opportunities](https://doi.org/10.1016/j.cell.2024.11.015). Cell, 2024.
  This Perspective proposes multiscale, multimodal neural networks for representing and simulating molecules, cells, and tissues. It discusses the data, evaluation, and collaboration needed to build virtual cells, providing a useful starting point for understanding where metabolic modeling fits into the broader vision.
  - Why read: Identify the scientific questions a virtual cell should support before deciding what its metabolic component should predict.
  - Reading note: The article sets out a research agenda; it does not present a completed system with all of the proposed capabilities.

- **AI-enabled fungal biomanufacturing** — [AI-enabled fungal biomanufacturing: from genome mining to the artificial intelligence virtual cell](https://europepmc.org/article/PMC/PMC13647374). Mycology, 2026.
  This review surveys AI for filamentous fungal biomanufacturing, spanning genome mining, enzymes and pathways, genome editing, metabolic modeling, and fermentation control. It presents omics, mechanistic models, and machine learning within a unified multiscale virtual-cell framework, emphasizing compartmentalized metabolism, secretion, and morphology-dependent production alongside data quality, cross-scale integration, interpretability, and experimental validation.
  - Why read: Connect GEMs and machine learning to a concrete manufacturing context. The discussion of compartments and secretion helps assess whether a proposed virtual-cell framework addresses fungal biology beyond a collection of separate tasks.
  - Reading note: The review provides no new quantitative benchmark, error-propagation analysis, or validation experiments for the proposed cross-scale integration. Its discussion of fungal GEMs cites existing models and dynamic FBA examples, leaving the added benefit over current hybrid models unresolved.

- **Review roadmap pairing data-driven methods with genome-scale metabolic modelling** — [Roadmap for inferring metabolic regulation using multiomics, machine learning, and genome-scale modeling.](https://doi.org/10.1038/s44324-026-00138-w). npj metabolic health and disease, 2026.
  This is a methods roadmap review that splits metabolic regulation into transcriptional, post-translational and allosteric layers, then surveys data-driven methods and genome-scale modelling methods with emphasis on discovering new regulators rather than simulating known mechanisms. Two tables record for each representative method its mathematical framework, required omics data, steady-state or dynamic character and validation status, together with a decision flowchart from choosing an organism to inferring mechanisms. The authors state explicitly that most listed tools are validated only retrospectively and suggest feeding computationally proposed regulatory relationships back into modelling, which both improves prediction and acts as a form of validation.
  - Why read: It supplies one of the most practical available checklists: which omics inputs each regulatory layer needs, whether methods hold under steady-state or dynamic conditions, and how far validation actually goes. For designing a pipeline from omics to regulation to flux, and for judging whether a claimed new regulator is credible, these tables are far more useful than generic discussion of AI.
  - Reading note: As a review it generates no new experimental data and runs no unified quantitative benchmark of the listed methods. Validation status entries are essentially the authors' summaries, and the boundary between retrospective and prospective validation depends on each primary study's own claims, so readers must still check samples and splits in the original work. The corpus is limited to model microbes and human cells, so experience does not transfer directly to non-model organisms.

## FBA and constraint-based modeling

- **COBRA Toolbox 3.0** — [Creation and analysis of biochemical constraint-based models using the COBRA Toolbox v.3.0](https://doi.org/10.1038/s41596-018-0098-2). Nature protocols, 2019.
  This protocol describes the construction and analysis of biochemical constraint-based models, including reconstruction, analysis, and applications. It complements introductory FBA material by expanding a mathematical optimization problem into a structured metabolic modeling workflow.
  - Why read: Consult standard procedures, analytical methods, and reproducible workflows for constraint-based modeling.
  - Reading note: The protocol includes many methods. A study should select those appropriate to its data and objective rather than apply them all.

- **COBRApy** — [COBRApy: COnstraints-Based Reconstruction and Analysis for Python](https://doi.org/10.1186/1752-0509-7-74). BMC systems biology, 2013.
  COBRApy provides Python interfaces for building, modifying, and analyzing constraint-based metabolic models. After learning FBA, readers can use it to turn stoichiometry, media definitions, and gene-reaction relationships into executable analyses such as growth prediction and gene deletion.
  - Why read: Start with hands-on reproduction of simple growth predictions and single-gene deletions.
  - Reading note: The software provides analysis and solver access; biological correctness still depends on the network and its constraints.

- **FBA** — [What is flux balance analysis?](https://doi.org/10.1038/nbt.1614). Nature biotechnology, 2010.
  An introduction to flux balance analysis, covering stoichiometric matrices, steady-state mass balance, reaction bounds, and objective functions. It provides the theoretical starting point for genome-scale metabolic models, enzyme-constrained models, and later approaches that combine constraints with machine learning.
  - Why read: Learn Sv = 0, feasible flux spaces, and objective functions before moving on to GEM research.
  - Reading note: FBA depends on steady-state assumptions, network boundaries, and the objective function. An optimal solution is not automatically the actual cellular flux state.

- **gpuGEM** — [gpuGEM: GPU-based linear optimisation of genome-scale metabolic models](https://arxiv.org/abs/2610.24106v1). arXiv, 2026.
  The open-source gpuGEM library formulates FBA and coupled constraints as linear programs for the NVIDIA cuOpt PDLP solver, using size-dependent precision, tolerances, and presolve settings. Across ten models with 95 to 1.18 million variables, the authors compare objective values, primal feasibility, and bound satisfaction with HiGHS and Gurobi and report 1.1- to 94-fold speedups. In eight models the objective reaction is fixed by its bounds, so agreement there is only a consistency check. A candidate-gene prioritization workflow falls from 41 to 21 seconds.
  - Why read: Gene-deletion scans, flux variability analysis, personalized models, and cohort studies require repeated solves. The study examines solver choice, feasibility, and numerical stability and offers an open implementation relevant to GPU-based GEM workflows.
  - Reading note: The accessible HTML conversion is truncated in Results, so some acceleration, residual-tolerance, and iteration details were verified only at abstract level. Speedups come from a single RTX A4500 workstation. Biological consequences of feasibility decisions across models with different degeneracy were not evaluated; practical gains require reproduction.

- **Systematic review of atom transition map prediction and leakage re-evaluation** — [Advances and challenges in the prediction of atom transition maps.](https://doi.org/10.1016/j.biotechadv.2026.109087). Biotechnology advances, 2026.
  This systematic review categorises and compares computational approaches for predicting atom transition maps, both per reaction and across whole networks, emphasising the growth of deep-learning methods used alone or combined with optimisation. The authors highlight data leakage in machine-learning prediction of atom transition maps for reactions sharing mechanisms, and demonstrate its severity by re-examining representative deep-learning models on a unified test set of reactions. Only the abstract was used this week because the journal is not open access and the Europe PMC full-text endpoint failed.
  - Why read: Atom transition maps are the prerequisite for isotope-tracing flux estimation, so leakage in their prediction systematically overstates the resolution and confidence of downstream flux inference. It puts the leakage problem squarely in front of metabolic network methods and is key to judging whether model-generated atom mappings can be trusted for 13C flux analysis.
  - Reading note: Full text was not obtained, so how the unified test set was built, how leakage is defined and quantified, and the actual performance drops after re-evaluation cannot be verified. The problem it raises matters, but no specific figures can be cited yet.

- **Database infrastructure redesign with versioning and REST API** — [SABIO-RK in 2027: enzyme kinetics data with modernized framework and enhanced data access.](https://doi.org/10.1093/nar/gkag1118). Nucleic acids research, 2026.
  SABIO-RK is an expert-curated database of biochemical reactions and enzyme kinetic parameters, and this update reports a comprehensive redesign of its infrastructure and interfaces: data entry, curation and public access are unified in a JSON-based framework with full version control for reproducibility, the new search interface exposes over 60 fields, and a RESTful API returns JSON, CSV, SBML or EnzymeML. As of September 2026 the database holds 76,973 entries from 8,149 publications covering 10,375 reactions, 2,315 EC numbers and 14,224 chemical compounds. Only the abstract was used because the publisher page returned 403 on both attempts.
  - Why read: The provenance of parameters is an underrated bottleneck for enzyme-constrained models. Version control plus REST and EnzymeML export means a fixed snapshot of training data and model parameters can be pinned and reproduced, which is direct infrastructure support for wiring kcat prediction into reconstruction and for preventing train and test sets from drifting as the database updates.
  - Reading note: Full text was not obtained, so the granularity of version control (per entry or whole-database snapshots), whether historical data remain retrievable, and the REST API's stability commitments and rate limits cannot be verified. Those details determine whether it can genuinely support reproducible research workflows.

## Genome-scale metabolic models and reconstruction

- **Yeast9** — [Yeast9: a consensus genome-scale metabolic model for S. cerevisiae curated by the community](https://doi.org/10.1038/s44320-024-00060-7). Molecular systems biology, 2024.
  A community-maintained genome-scale metabolic model of Saccharomyces cerevisiae. The authors integrate single-cell transcriptomics, proteomics, and mutant expression data to study osmotic and nitrogen-source adaptation, and compare model-derived flux representations with expression representations for functional prediction.
  - Why read: Learn how a working GEM is maintained, how omics data are integrated, and how genetic perturbation analyses are designed.
  - Reading note: Fluxes obtained by constraining a model with expression data are model inferences and should be checked against measured fluxes or independent phenotypes.

- **Human1** — [An atlas of human metabolism](https://doi.org/10.1126/scisignal.aaz1482). Science signaling, 2020.
  Human1 integrates previous human metabolic reconstructions into a unified model for omics analysis and tissue- and disease-related metabolism research. Reading it alongside yeast models helps explain how human metabolic networks, gene annotations, and condition-specific analyses fit together.
  - Why read: Use a maintained reference model when moving from microorganisms to human cells.
  - Reading note: A generic human network must be adapted to tissue, cell state, and culture conditions; it is not automatically a model of a particular cell.

- **Virtual Metabolic Human** — [The Virtual Metabolic Human database: integrating human and gut microbiome metabolism with nutrition and disease](https://doi.org/10.1093/nar/gky992). Nucleic acids research, 2019.
  The Virtual Metabolic Human database integrates human and gut microbial metabolism with nutrition and disease information. It indexes reactions and metabolites across host, microbes, and diet and is a useful reference for organizing metabolic research resources and checking identifiers.
  - Why read: Look up metabolites, reactions, and biological context and explore the organization of host and microbial metabolism.
  - Reading note: Database associations and model entries need interpretation in the specific study context and do not replace condition-specific measurements.

- **Recon3D** — [Recon3D enables a three-dimensional view of gene variation in human metabolism](https://doi.org/10.1038/nbt.4072). Nature biotechnology, 2018.
  Recon3D links the human metabolic network with information including protein three-dimensional structures to analyze potential metabolic consequences of genetic variation. It illustrates a multiscale organization from genes and enzyme structures to systems-level phenotypes.
  - Why read: Understand how human GEMs can connect protein structure and genetic variation.
  - Reading note: Mapping structural information onto a network does not determine the intracellular kinetic effect of every variant.

- **CarveMe** — [Fast automated reconstruction of genome-scale metabolic models for microbial species and communities](https://doi.org/10.1093/nar/gky537). Nucleic acids research, 2018.
  CarveMe automatically reconstructs genome-scale metabolic models for microbial species and communities from a universal model. It makes reconstruction a repeatable computational process and provides a platform for studying large-scale modeling, network gaps, and community metabolic exchange.
  - Why read: Understand the roles of automated reconstruction and manual curation, and build microbial models for methodological experiments.
  - Reading note: Automated reconstruction and gap filling depend on prior knowledge and culture conditions. Key reactions and predicted phenotypes still require review.

- **Literature and defined-media driven manual reconstruction of an LGG GEM** — [Nutrient control enables metabolic reconstruction of <i>Lacticaseibacillus rhamnosus</i> GG and analysis of secretions.](https://doi.org/10.1128/msystems.01124-26). mSystems, 2026.
  The authors present the first curated genome-scale model for the probiotic Lacticaseibacillus rhamnosus GG, reconstructed and validated by combining several automatically generated drafts, published studies and high-throughput defined-medium experiments. The results include a set of chemically defined media, extensive single-component nutrient dropout growth data, in silico plus in vitro comparisons of secretion products, lactate and indole-3-carboxaldehyde, and an in silico characterisation of LGG nutrient requirements. This entry rests on the abstract because the article is not open access and has no PMCID, so full text was not obtained.
  - Why read: Nutrient requirement data are a direct source of usable constraints. Compared with draft models built on topology alone, this phenotype-closed reconstruction is the key evidence for judging whether a model can be trusted for medium design and gut-environment simulation.
  - Reading note: Full text was not obtained, so replicate counts, the specific growth-call thresholds and the agreement between model predictions and in vitro results cannot be verified. Until those numbers are checked the model should not be cited as an experimentally validated simulation tool.

## Enzyme constraints and kinetic parameters

- **EnzymeTuning** — [EnzymeTuning improves enzyme-constrained metabolic modeling and proteome abundance prediction through deep learning](https://doi.org/10.1038/s41467-026-73744-3). Nature communications, 2026.
  EnzymeTuning uses a generative adversarial network to optimize kcat values globally within enzyme-constrained metabolic models and incorporates protein degradation constants to infer protein synthesis rates. The authors evaluate metabolic and proteome-abundance predictions across yeast species and E. coli and examine enzyme allocation under nutrient limitation.
  - Why read: Compare predicting kcat independently with jointly optimizing parameters for a systems model.
  - Reading note: Optimized parameters serve model fitting. Whether they correspond to independently measured intracellular enzyme kinetics requires additional verification.

- **UniKP** — [UniKP: a unified framework for the prediction of enzyme kinetic parameters](https://doi.org/10.1038/s41467-023-44113-1). Nature communications, 2023.
  UniKP uses protein and substrate representations to predict multiple enzyme kinetic parameters. It can be read alongside DLKcat to compare data curation, sequence and chemical representations, prediction tasks, and applications to enzyme engineering and systems modeling.
  - Why read: Compare the learning problems for kcat, Km, and related parameters and establish simple, inspectable baselines.
  - Reading note: How similar sequences and identical substrates are assigned to training and test sets strongly affects the interpretation of generalization.

- **DLKcat** — [Deep learning-based kcat prediction enables improved enzyme-constrained model reconstruction](https://doi.org/10.1038/s41929-022-00798-z). Nature Catalysis, 2022.
  DLKcat predicts enzyme turnover numbers, kcat, from protein sequences and substrate structures and uses those predictions to construct enzyme-constrained models. It connects enzyme-level supervised learning with systems-level phenotype prediction, showing how parameter prediction can affect downstream metabolic modeling.
  - Why read: Trace how errors in sequence- and substrate-based parameter prediction propagate through a metabolic network.
  - Reading note: The in vitro kinetic training data are sparse and noisy. Predicted values should not be equated directly with actual intracellular turnover numbers.

- **GECKO** — [Improving the phenotype predictions of a yeast genome-scale metabolic model by incorporating enzymatic constraints](https://doi.org/10.15252/msb.20167411). Molecular systems biology, 2017.
  GECKO adds enzyme constraints to metabolic reactions, bounding flux by enzyme abundance multiplied by its turnover number. The yeast study examines carbon sources, stress, and pathway overexpression, and shows how quantitative proteomics can narrow the feasible flux space.
  - Why read: Understand how a GEM becomes an enzyme-constrained GEM and what information protein abundance and kinetic parameters each contribute.
  - Reading note: The resulting flux ranges depend on how enzyme abundance, kinetic parameters, and enzyme capacities are specified.

- **Semi-supervised kcat prediction** — [Going beyond labels: Semi-supervised learning for enzyme kinetic parameter prediction](https://doi.org/10.64898/2026.10.15.759462). Preprint, 2026.
  This preprint proposes regularized semi-supervised kcat prediction using enzyme-substrate pairs that lack kcat but have other kinetic records. Rather than assign pseudo-labels, it trains with labeled and unlabeled examples together. On CataPro data clustered at 40% sequence identity, neural consistency and graph Laplacian regularization reportedly benefit from unlabeled records; gains require sufficient labeled data and saturate after several thousand unlabeled records. This description is based on the abstract.
  - Why read: Explore incomplete kinetic records as additional information for sparse kcat prediction and consider the role of feature-space density, rather than only proximity, when constructing training sets and benchmarks.
  - Reading note: Only the abstract was checked. Detailed splits, explicit sequence-cluster or enzyme-family holdouts, and gains on independent external datasets remain unverified. There is no verified downstream enzyme-constrained-model evaluation, so effects on flux prediction cannot yet be assessed.

- **Two-stage ESM-2 embeddings plus random forest EC classification** — [A Two-Stage ESM-Based Machine Learning Pipeline for Robust Hierarchically Evaluated Enzyme Function Prediction.](https://doi.org/10.34133/csbj.0246). Computational and structural biotechnology journal, 2026.
  ESM-ECForest is a two-stage pipeline that first converts proteins into fixed-length embeddings with the ESM-2 protein language model, then uses random forests trained on UniProtKB/Swiss-Prot 2026_01 to separate enzymes from non-enzymes and finally assign EC numbers hierarchically to predicted enzymes. On an external benchmark of 25,778 sequences, weighted F1 fell from 0.94 at EC level 1 to 0.90 at level 4. Ablations show that replacing the predicted gate with true enzyme status raises level-4 weighted F1 from 0.902 to 0.921, while removing the gate drops it to 0.863, indicating that gate errors, not EC assignment, dominate.
  - Why read: Enzyme annotation is the upstream entry into GEM reaction and gene mapping, so misannotation becomes spurious network reactions. Splitting scores by EC level and attributing error to the gate rather than to EC assignment directly informs whether language-model annotation is worth wiring into reconstruction and at which level manual review is needed.
  - Reading note: Training and validation used only UniProtKB/Swiss-Prot, so evaluation is confined to the taxonomic and EC-label space represented during training. Performance on unrepresented microbial genomes or metagenomes is not reported, and the downstream effect of annotation errors on a GEM is not quantified.

- **Review of AI applications in computational enzymology** — [Harnessing artificial intelligence to understand enzyme catalysis and discover new enzymes.](https://doi.org/10.1016/j.sbi.2026.103422). Current opinion in structural biology, 2026.
  The review surveys four areas where AI and machine learning are transforming computational enzymology: enzyme discovery and functional annotation, kinetic parameter prediction, understanding of protein dynamics and reaction mechanisms, and decoding protein allostery, together with outstanding technical challenges. It is oriented towards simulation and design rather than benchmark comparisons on specific datasets. Only the abstract was used this week because the Europe PMC full-text endpoint returned 500 on both attempts, so no full text was obtained.
  - Why read: The usability of enzyme-constrained models depends on reliable kcat and kinetic parameter prediction. The review offers a partition of the field that helps judge which parameter classes are ready to enter model constraints and which remain mechanistic exploration.
  - Reading note: Full text was not obtained, so the representative work, performance levels and failure modes for each of the four areas cannot be verified. As an opinion-style review it offers no comparable quantitative conclusions and cannot support any claim that a given parameter class is accurate enough.

- **Deep-learning kcat prediction with uncertainty fed into enzyme-constrained GEMs, retuned by simulated annealing** — [kinGEMs: A robust and scalable framework for resource-constraint models through stochastic tuning of deep learning-predicted kinetic parameters.](https://doi.org/10.1371/journal.pcbi.1014881). PLoS computational biology, 2026.
  The authors combine CPI-Pred, which predicts kcat from sequence and compound embeddings and reports uncertainty, with kinGEMs, which inserts those parameters into enzyme-constrained GEMs at increasing constraint strength and then retunes kinetic parameters at the model level by simulated annealing. Measured by FVA, median flux variability falls monotonically from 4.7 in the baseline GEM to 0.05, an approximately 94-fold contraction, while post-tuning restores biomass flux. Comparison against measured 13C MFA flux ranges shows the constrained intervals sit closer to experiment. Across 15 conditions and four kcat sources, predicted enzyme abundances correlate with measured proteomics at Pearson r of only 0.27 to 0.46. The pipeline was run at scale to produce enzyme-constrained models for 93 BiGG models.
  - Why read: It replaces kcat-prediction correlation as the yardstick with two model-level axes: how much the solution space contracts (precision) and whether it moves closer to measured flux and proteomics (accuracy), using ablations to expose the trade-off between constraint strength and biomass cost. This is a directly reusable evaluation structure for deciding whether ecGEMs can be used in non-model organisms and for honestly reporting their gains and costs.
  - Reading note: A top proteomic correlation of only 0.46 shows molecular-level parameter error remains large, so part of the model-level improvement comes from system-level compensation by simulated annealing. The 93 models were only checked with aggregate statistics such as feasibility rather than individually validated, and models whose gene IDs could not be mapped were skipped, so generating models at scale is not the same as making them trustworthy. All validation compares against previously published data, with no new isotope experiments.

## Machine learning and mechanistic models

- **Supervised learning from omics to flux** — [Predicting metabolic fluxes from omics data via machine learning: Moving from knowledge-driven towards data-driven approaches](https://doi.org/10.1016/j.csbj.2023.10.002). Computational and structural biotechnology journal, 2023.
  The study trains supervised models on Escherichia coli transcriptomics, proteomics, and flux data and compares internal and external flux predictions with parsimonious FBA. It offers a direct entry point for comparing data-driven mappings with classical constraint-based optimization before considering their integration.
  - Why read: Establish simple omics-to-flux baselines and identify the training labels and target conditions.
  - Reading note: Dataset size, condition splits, and available inputs determine extrapolation ability. ML2Flux has not been verified as the formal method name.

- **Neural-mechanistic hybrid models** — [A neural-mechanistic hybrid approach improving the predictive power of genome-scale metabolic models](https://doi.org/10.1038/s41467-023-40380-0). Nature communications, 2023.
  The authors combine neural networks with constraint-based metabolic models to predict microbial phenotypes, evaluating E. coli and Pseudomonas putida under different media and gene-knockout conditions. The approach learns to compensate for incomplete mechanistic inputs while retaining metabolic network constraints.
  - Why read: Identify exactly which unknown quantity the neural network supplies and how mechanistic constraints enter training and prediction.
  - Reading note: Training phenotypes are still required. Generalization across species or beyond the studied culture conditions must be evaluated separately.

- **Deuterium imaging and GEM integration** — [Uncertainty-aware integration of deuterium metabolic imaging with genome-scale metabolic modeling reveals diet-associated feasible-space remodeling in mouse skeletal muscle](https://arxiv.org/abs/2610.15175v1). arXiv, 2026.
  This preprint proposes an uncertainty-aware workflow that integrates dynamic deuterium metabolic imaging into GEMs through soft flux constraints. Dynamic spectra follow labeled glucose administration in three muscle types in control and high-fat-diet mice, with a hierarchical four-state kinetic model for labeling. Because glucose labeling is more reliable than lactate and glutamate/glutamine signals, only two anchors are used: glucose handling mapped to hexokinase flux, and glucose-derived oxidative entry mapped to pyruvate dehydrogenase flux. This description is based on the abstract.
  - Why read: Consider how noisy in vivo tracer signals can constrain GEMs through intervals rather than point estimates, and how unreliable signals are excluded. This helps distinguish feasible flux ranges from directly measured fluxes when interpreting flux variability analysis.
  - Reading note: Only the abstract was checked. The robustness of the inferred intervals, resampling strategy, and independent tracer validation remain unverified. The magnitude and reliability of subsystem and high-fat-diet effects therefore remain uncertain.

- **ICA-derived iModulons combined with FBA on a genome-scale model** — [Investigation of iModulons in Clostridium thermocellum to characterize condition-specific changes in co-regulated genes](https://doi.org/10.21203/rs.3.rs-11542608/v1). Preprint, 2026.
  The preprint applies independent component analysis to 223 RNA-seq samples from 10 independent studies and resolves 67 iModulons for Clostridium thermocellum, explaining 80.4% of transcriptomic variance. The authors regress module activities against ethanol titre, using leave-one-out cross-validation and AIC, and find the sulfate assimilation module the strong predictor (single-factor leave-one-out R² of 0.48 versus 0.51 for a two-factor model, with only the sulfate module significant). They then run FBA on the organism's genome-scale model with simulated knockouts and dilution-rate constraints to propose that sulfate assimilation and ethanol production are coupled through intracellular redox balance, and to nominate engineering targets.
  - Why read: It demonstrates a concrete path for coupling top-down regulatory inference with GEMs: first obtain modules from public transcriptomes by unsupervised decomposition, then use FBA to translate module activity into fluxes and a redox explanation. It illustrates both how transcriptomes can genuinely enter a model rather than being treated as fluxes, and how cross-validation instead of in-sample fit should screen candidate regulators.
  - Reading note: The link between regulation and production rests entirely on association and simulation: a leave-one-out R² of about 0.51 leaves nearly half the variance unexplained, and the authors state the second module was not significant. The redox coupling and engineering targets proposed by FBA have no mutant or fermentation validation, so the mechanism remains a hypothesis to be tested rather than an established regulatory relationship.

## Single-cell and spatial metabolism

- **SCOOTI** — [Inferring metabolic objectives and trade-offs in single cells during embryogenesis](https://doi.org/10.1016/j.cels.2024.12.005). Cell systems, 2025.
  SCOOTI combines omics, metabolic modeling, and machine learning to infer metabolic objectives and trade-offs in single cells. The authors analyze embryonic development, cell-cycle phases, and quiescence and validate inferences using evidence including essential genes from CRISPR screens.
  - Why read: Move beyond a fixed biomass-maximization objective to ask which metabolic needs different cells prioritize.
  - Reading note: Inferred objectives depend on the model and candidate objective set. Independent functional measurements remain important for their biological interpretation.

- **METAFlux** — [Characterizing cancer metabolism from bulk and single-cell RNA-seq data using METAFlux](https://doi.org/10.1038/s41467-023-40457-w). Nature communications, 2023.
  METAFlux links gene expression with constraint-based modeling to characterize cancer metabolism from bulk and single-cell RNA data. Alongside scFEA and Compass, it provides an entry point for comparing network definitions, cellular differences, and downstream validation.
  - Why read: Compare different RNA-to-metabolism inference methods on the same biological question.
  - Reading note: Mapping transcription to reaction activity involves assumptions. Agreement between methods alone does not establish the actual flux state.

- **scFEA** — [A graph neural network model to estimate cell-wise metabolic flux using single-cell RNA-seq data](https://doi.org/10.1101/gr.271205.120). Genome research, 2021.
  scFEA represents a metabolic network as a factor graph and uses graph neural networks and flux-balance constraints to infer cell-wise metabolic flux from single-cell RNA data. The authors also generate matched metabolomics and RNA data to compare predicted changes with metabolite changes under oxygen and genetic perturbations.
  - Why read: Follow the assumptions linking RNA to metabolic state and examine how cell-to-cell heterogeneity enters the model.
  - Reading note: Metabolite abundance changes used for validation differ from direct flux measurements. That distinction remains necessary when interpreting RNA-inferred flux.

- **Compass** — [Metabolic modeling of single Th17 cells reveals regulators of autoimmunity](https://doi.org/10.1016/j.cell.2021.05.045). Cell, 2021.
  Compass combines single-cell RNA with metabolic network analysis to characterize Th17 metabolic states and propose polyamine-metabolism hypotheses related to pathogenic potential. Metabolic assays, chemical and genetic perturbations, and in vivo studies test the candidates, illustrating how computational analysis can guide experiments.
  - Why read: Follow the concrete sequence from transcriptomic inference through pathway selection to functional experiments.
  - Reading note: Computational scores describe network-supported metabolic states and should not be treated as directly measured absolute fluxes in individual cells.

- **scRNA-seq-informed ensemble GEM modelling with four audit safeguards** — [FluxSprout: Single-cell metabolic modeling of vascular sprouting in zebrafish](https://doi.org/10.64898/2026.10.24.761567). Preprint, 2026.
  The preprint introduces FluxSprout, a framework that combines 10,090 quality-controlled single-cell transcriptomes with Zebrafish-GEM to reconstruct network ensembles for 14 endothelial and haemogenic states, guarded by four audits: stoichiometric, loop, cell-cycle-controlled testing and ensemble specificity screening. It reports four inorganic pyrophosphatase reactions misannotated as oxidative phosphorylation that create apparent pathway essentiality only when exchange fluxes are unbounded; 19.5% of reactions could carry thermodynamically infeasible loop flux, including every candidate of a conventional screen; and across 825 genes and four network-extraction settings, no candidate was called by more than one setting. These statements are based on the abstract only.
  - Why read: It treats network annotation uncertainty, thermodynamic feasibility and ensemble specificity as evaluation targets on par with flux prediction, and quantifies how easily a conventional single-cell metabolic screen is driven by reconstruction artefacts. It is a directly reusable checklist for designing evaluation protocols for single-cell metabolic inference and for judging candidate robustness.
  - Reading note: The authors state the data come from a single pooled clutch and require experimental validation. More importantly, only the abstract was read, so the exact implementation of the four audits, the definition of the cell-cycle control and how transcriptomes enter flux constraints were not verified, leaving open whether these discount factors hold for other tissues or models.

## Experimental data and model validation

- **MEMOTE** — [MEMOTE for standardized genome-scale metabolic model testing](https://doi.org/10.1038/s41587-020-0446-y). Nature biotechnology, 2020.
  MEMOTE introduces standardized tests for genome-scale metabolic models, including annotation and stoichiometric consistency checks. It turns technical validation after reconstruction into a repeatable, comparable workflow and provides useful foundational checks for new or automatically reconstructed models.
  - Why read: Check structural and consistency requirements before comparing predictive performance.
  - Reading note: Passing structural and annotation tests does not establish experimental validity for growth, perturbation, or flux predictions.

- **Manually curated GEM with FBA, gap filling and Biolog / auxotrophy validation** — [An experimentally validated manually curated genome-scale metabolic model of Enterococcus faecium TX0016 reproduces high-throughput phenotyping data](https://europepmc.org/article/PMC/PMC13691439). Frontiers in microbiology, 2026.
  The authors manually curated iDR478 for endocarditis isolate TX0016, ran FBA with COBRApy 0.25 and glpk, set reversibility bounds from BiGG and the E. faecalis template model, filled network gaps, and then validated phenotypes. Using a 0.078 per hour growth threshold, the model predicted growth on 40 of the 46 Biolog substrates scored as utilised, an accuracy of 86.9%, with six false negatives. Essentiality predictions for amino-acid dropout experiments agreed fully with the experiments, whereas gene essentiality reached only an MCC of 0.27 and sensitivity 0.39, which the authors attribute to transcriptional regulation and differing phenotype endpoints.
  - Why read: It is a rare case that puts manual curation, high-throughput phenotype validation and an honest error breakdown in one paper. It supplies a comparable baseline for deciding whether a same-species model supports nutrient control, medium design and gene-essentiality screening, and shows concretely how different validation endpoints change conclusions.
  - Reading note: Validation rests on a single strain and bulk phenotype microarrays without isotope tracing or measured fluxes. A gene-essentiality MCC of 0.27 implies that using this model directly for essential-gene or drug-target screening will produce many false positives and negatives, and the paper does not state the operating range that is acceptable at a given false-positive rate.

- **Fisher-information identifiability plus MFA-guided structural repair of dynamic FBA** — [An integrated identifiability and metabolic flux analysis workflow for reducing and repairing dynamic CHO metabolic models](https://doi.org/10.64898/2026.10.26.761781). Preprint, 2026.
  The preprint presents an integrated workflow combining Fisher information matrix identifiability diagnostics, uncertainty propagation and metabolic flux analysis to reduce and repair a kinetically constrained dynamic FBA model of CHO perfusion culture. Using Control medium data the model was cut from 48 to 43 kinetic parameters while still fitting 23 measured extracellular species. It predicted viable cell density and antibody titre in an amino acid supplemented Medium C but missed the reversal of glutamate metabolism and the rise in lactate, with 79% of experimental points outside the 95% parameter-propagated interval, which the authors attribute to structural rather than parameter error. These statements rest on the abstract only.
  - Why read: It demonstrates a frequently skipped diagnostic order: when a model fails to predict, first use interval coverage to separate structural error from parameter uncertainty, then decide whether to add parameters or change the network. For assessing transferability of dynamic flux models and fermentation digital twins this ordering is more useful than immediate refitting.
  - Reading note: Only the abstract was read, so the exact construction of the Fisher information matrix, the assumptions behind uncertainty propagation (notably parameter correlation and distribution) and how MFA yields the two rate constants were not verified. The model remains limited to one cell line and two media, and the authors note the failed modes are not fully repaired, so the workflow cannot yet be taken as solving structural error.

- **PRISMA 2020 rapid systematic review of computational biomarker tools** — [Computational tools for biomarker identification in inborn errors of metabolism: A rapid systematic review.](https://doi.org/10.1016/j.ymgme.2026.110316). Molecular genetics and metabolism, 2026.
  This is a rapid systematic review following PRISMA 2020 that searched PubMed and EMBASE for the past decade, screening 955 records down to 13 eligible studies on computational tools for biomarker discovery in inborn errors of metabolism. It groups them into machine learning and AI, genome-scale and constraint-based modelling, systems biology and network modelling, and quantitative systems pharmacology, and argues that combining computational tools with conventional methods may improve mechanistic interpretability. Only the abstract was used this week because the Europe PMC full-text endpoint was unavailable and no full text was obtained.
  - Why read: It provides a rare quantitative signal: only 13 eligible studies in a ten-year search shows how thin the evidence for constraint-based modelling and machine learning still is in rare metabolic disease, the setting that most needs virtual metabolism. That helps distinguish a methods gap from a data gap.
  - Reading note: Full text was not obtained, so the model types, validation approaches and bias assessment of the 13 studies cannot be verified, and the claim that combination improves interpretability has no quantitative support in the abstract. The search was limited to PubMed and EMBASE, which may miss engineering and preprint literature.

## Weekly archive

- [2026-11-15](weekly/2026-11-15.md) (Chinese)
- [2026-11-08](weekly/2026-11-08.md) (Chinese)
- [2026-11-01](weekly/2026-11-01.md) (Chinese)
- [2026-10-23](weekly/2026-10-23.md) (Chinese)

## Data and maintenance

- `data/papers.json`: paper records and bilingual reading annotations.
- `data/weeks/`: weekly snapshots, retrieval sources, and editorial selections.
- `scripts/radar.py`: collection, validation, rebuilding, and publishing.
- `prompts/weekly.zh-CN.md`: instructions for the weekly DeepSeek Harness task.

The build generates both `README.md` (English, the default GitHub landing page) and `README.zh-CN.md` (Simplified Chinese). Use the language links at the top to switch. Weekly reports and the dashboard remain in Chinese.

Titles, venues, and dates are checked against DOI registration metadata and Europe PMC where available. Records retain their verification date and evidence level. Corrections and additional references are welcome.
