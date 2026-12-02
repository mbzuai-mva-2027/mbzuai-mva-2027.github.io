Faculty of the Division of Computing and Mathematical Sciences (CMS) at MBZUAI (Mohamed bin Zayed University of Artificial Intelligence), in Abu Dhabi, propose the research internships below to students of the MVA master's (Mathématiques, Vision, Apprentissage, ENS Paris-Saclay).

- **Length:** at least 4 months, starting from April 2027.
- **Position at MBZUAI:** Visiting Student.
- **How to apply:** contact the professor who proposes the internship; the email address is given with each proposal.

## Proposals

1. GNNs for Relational Data and Databases (Qirong Ho, with Yanlei Diao)
2. Formal Verification for Code Generation by Language Models (Youcheng Sun)
3. Mechanism-Aware Graph Learning for Drug Repurposing in Alzheimer's Disease (Mohammad Yaqub)
4. Teaching Humanoid Robots to Rearrange a Room with World-Action Models (Ivan Laptev)

---

## GNNs for Relational Data and Databases

- **Supervisors:** Qirong Ho (MBZUAI) and Yanlei Diao (École Polytechnique)
- **Duration:** 4 months, starting April 2027
- **Contact:** [qirong.ho@mbzuai.ac.ae](mailto:qirong.ho@mbzuai.ac.ae)

This internship is a collaboration between Prof Qirong Ho (MBZUAI) and Prof Yanlei Diao (École Polytechnique). Interns will choose from one of two topics:

### Topic A — GNNs at Scale: How Can We Train Them Faster?

Graph neural networks (GNNs) have potential in applications ranging from fraud detection to healthcare, but recent benchmarking by our group shows that many GNNs struggle to scale to graphs with millions of nodes and edges. This internship will explore how to train GNNs efficiently on large graphs using multiple GPUs. Where does training slow down most: data loading, GPU memory, or communication between GPUs? How can we batch or partition graphs to keep GPUs equally busy when some parts of the graph are much denser than others? Can the training system automatically choose a strategy based on the graph and the available hardware? The student will select one of these questions, prototype an approach, and measure how it affects training time, memory use, and model accuracy.

### Topic B — Beyond Tables: A Foundation Model for Temporal and Relational Data

Relational foundation models learn from linked tables. But in data such as electronic health records, when events happen and in what order can matter as much as how records are linked. This internship will contribute to building a foundation model that learns from both relational structure and the way data evolve over time. How should a graph represent relationships across tables, event order, and irregular time gaps? What pretraining strategy best captures both structure and timing: predicting masked attributes, reconstructing relationships, or predicting future events? How much labeled data is needed to fine-tune the model for a new prediction task? The student will focus on one of these questions and test it using an existing graph-learning pipeline.

---

## Formal Verification for Code Generation by Language Models

- **Supervisor:** Youcheng Sun
- **Duration:** 4 months
- **Contact:** [youcheng.sun@mbzuai.ac.ae](mailto:youcheng.sun@mbzuai.ac.ae)

A language model can write a program that passes its tests and still fails on an input nobody thought to try. Formal verification offers a way to reason mathematically about whether a program meets its requirements across all permitted inputs.

During this internship, you will develop methods that use formal verification to guide language models as they generate code. The aim is to provide guarantees about the code’s functional behaviour and security.

An interest in mathematical reasoning, programming languages, or machine learning is a good starting point. Prior programming experience is helpful, and you can learn the verification tools during the internship.

---

## Mechanism-Aware Graph Learning for Drug Repurposing in Alzheimer's Disease

- **Supervisor:** Mohammad Yaqub
- **Duration:** 4 months
- **Contact:** [mohammad.yaqub@mbzuai.ac.ae](mailto:mohammad.yaqub@mbzuai.ac.ae)

Alzheimer's disease involves molecular alterations across interacting genes, proteins, and biological pathways, yet many computational drug repurposing methods rank compounds using isolated drug-target relationships or transcriptional signature reversal. Although these approaches can identify compounds that oppose disease-associated expression patterns, they do not necessarily establish how the compounds act on relevant disease mechanisms. This project asks whether explicitly modeling biological interactions and pathway-level evidence can improve the reliability and interpretability of computational drug prioritization for Alzheimer's disease.

The student will develop a mechanism-aware heterogeneous graph learning framework connecting genes, proteins, biological pathways, and drug compounds. The graph will integrate Alzheimer's disease-associated transcriptomic signatures, molecular interaction networks, pathway memberships, drug-target relationships, and drug-induced perturbation profiles. Graph representations will be learned to prioritize compounds according to their predicted effects on disease-relevant molecular subnetworks. A central machine learning challenge will be to incorporate mechanism-consistency constraints and interpretable subgraph evidence, allowing drug rankings to be supported by biologically meaningful interactions rather than similarity scores alone.

The project will use accessible or approved research resources, including AMP-AD, LINCS L1000, Open Targets, and ChEMBL. Experiments will compare the framework against transcriptional signature reversal, network-proximity methods, and graph-based drug repurposing baselines. Evaluation will examine ranking stability, generalization to held-out molecular relationships, and consistency with independent genetic, pathway, or pharmacological evidence, with careful separation of training and validation information. The expected outcome is a reproducible graph learning pipeline and a mechanistically supported ranking of potential Alzheimer's drug candidates for subsequent experimental assessment, without claiming that computational predictions establish therapeutic efficacy.

---

## Teaching Humanoid Robots to Rearrange a Room with World-Action Models

- **Supervisor:** Ivan Laptev
- **Duration:** 4 to 6 months, starting April 2027
- **Contact:** [ivan.laptev@mbzuai.ac.ae](mailto:ivan.laptev@mbzuai.ac.ae)

How can a humanoid robot push a box against a wall or move a chair to make room at a table? This Master’s internship in Prof. Ivan Laptev’s Embodied Perception lab [1] at MBZUAI will build on iGPC [2], our humanoid controller for tasks such as pushing a box while walking. The project will start with one household task in simulation, moving a box to a specified position and orientation.

The project will train a World-Action Model (WAM) on simulated interactions. Given a depth image, the robot’s body state, and a proposed sequence of actions, the model will predict how the robot and box will move. The project will then use the model as a differentiable simulator to fine-tune the pushing policy. Can the robot learn where to push to turn the box and when to stop so it reaches the target? The project will compare the resulting policy with the original iGPC controller by measuring placement accuracy and how often the robot stays balanced across different box weights and floor surfaces. Moving a second household object, such as a chair, would provide a natural extension.

[1] Embodied Perception Lab @MBZUAI

[2] Muraleedharan et al. "iGPC: Generative Motion Priors for Object-Aware Humanoid Interaction." arXiv preprint arXiv:2610.08120 (2026).
