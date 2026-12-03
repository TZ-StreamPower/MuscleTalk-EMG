# Research Question Development

Project manifesto and evidence-to-prototype rationale | v0.2.0 | 2 December 2026 | Pre-pilot update

## 1. Project manifesto: from communication to access

The project began with a concern about everyday communication for adults with chronic post-stroke aphasia. The initial concept proposed an AI-assisted AAC interface to support expression, choice and communication repair. Its motivation was to preserve the user’s autonomy rather than generate messages on their behalf. However, improving an interface alone does not resolve access barriers for people who also experience upper-limb motor impairment.

The manifesto is to design around available voluntary muscle activity rather than demand a conventional button press or a completed gesture. The objective is not to restore movement or infer language, but to translate detectable activity into user-controlled communication. Following mentor consultation, the output becomes a minimal embedded AAC terminal, rather than an external AAC application.

## 2. Development of the research question

| Stage / period | Design decision and rationale |
| --- | --- |
| 01 / October–early November | AAC and communication repair; explored choice-based interfaces and external button access. |
| 02 / 18–23 November | Mentor feedback narrowed the user group and task. Shifted from completed gestures towards detectable activity during movement attempts. FES was considered, then excluded because clinical actuation exceeded scope. |
| 03 / 24–30 November | RMMS EMG coding methods and the existing EMG-switch precedent shaped a feasible single-channel MCI. Selected MyoWare and wireless acquisition; retained AAC as an existing application. |
| 04 / 1 December | Pre-pilot baseline: opening and closing as candidates; thresholding first; SVM only if justified; one-switch fallback. |
| 05 / 2 December | Mentor-agreed update: replace external AAC with CoreS3 binary terminal; retain single-channel MCI and remove extra manual controls. |

![Research development and pilot decision gate](figures/rq-development.png)

*Figure 1. Research development: from communication repair to embedded AAC; the pilot determines the input pathway.*

**Current research question.** How reliably can a single-channel surface electromyography (sEMG)-based muscle-computer interface translate voluntary muscle activity into binary commands for augmentative and alternative communication?

Experimental question. Can attempted hand opening and closing be distinguished at one fixed electrode placement? If not, can one reliable voluntary activation support Yes/No selection through automatic scanning? Both are technical feasibility questions; neither assumes clinical effectiveness.

## 3. Literature review: evidence and design implications

The following evidence chain separates clinical motivation, HCI precedent and proposed design decisions. The sources establish plausibility and constraints; the prototype experiment must establish performance under the present hardware conditions.

| Evidence / source | What the source supports | Implication for this project |
| --- | --- | --- |
| AAC and aphasia [1] | AAC has a role in supporting post-stroke communication. | Retain aphasia as the user context; study access rather than language recovery. |
| Ability-based design [2] | Design systems around users’ abilities. | Calibrate to available activity; no required touch or manual control during communication. |
| Attempted movement [3] | Analysis of 35 chronic stroke patients found residual EMG informative for rest versus attempted movement; decoding performance varied with impairment. Combined EEG/EMG performed better. | Explore voluntary activation without requiring large movement. Does not establish single-channel opening/closing recognition. |
| AAC switch precedent [4] | Boston University / Madonna developed an open sEMG switch for AAC access, including placement and calibration guidance. | Retain the switch-access principle and adapt it to the embedded terminal; switch access is not a new invention. |
| EMG switch evaluation [5] | A dry-sensor switch study reported feasible access for some users but false activations and setup complexity were barriers. | Measure unintended activation, missed inputs and setup burden; do not rely on accuracy alone. |
| MCI in HCI [6] | CHI 2026 work addresses open, calibration-free muscle-computer interfaces using public data and a Myo armband. | Use as a methodological precedent for interactive evaluation, not as a directly transferable model for MyoWare. |

## 4. Remaining evidence gaps

Priority A — target-user access. Review AAC access needs specifically for people with co-occurring aphasia and upper-limb impairment. Do not infer the prevalence or usability of this subgroup from general stroke evidence. Search: “post-stroke aphasia upper limb impairment AAC access”.

Priority B — signal separability. Review electrode placement and single-channel envelope recognition for hand opening and closing. The decisive evidence will be the pilot, using the actual sensor and a fixed placement. Search: “single-channel surface EMG hand opening closing threshold”.

Priority C — embedded interaction. Verify the MyoWare BLE link, CoreS3 display/audio and recognition replay [7–8]. Check legibility, timing, no-output states and automatic scanning; do not claim target-user usability from healthy self-testing.

Zotero tracking: match the DOI or source URL in Section 6 to existing items before importing; record an item link, reading status, finding and design implication for each. The local Zotero library has not been accessed in this review.

Companions: Experimental Design v0.2.0 and Project Update Report #2. Research repository: [EMG-MCI-AAC-RMMS-Individual-Project](https://github.com/TZ-StreamPower/EMG-MCI-AAC-RMMS-Individual-Project)

## 5. Design and prototyping: from proposal to evidence

The intended output is a dual-ESP32 prototype: MyoWare 2 and surface electrodes acquire one channel; its Wireless Shield transmits ENV data to Python during development and to CoreS3 for the final direct BLE link. The terminal runs validated lightweight MCI logic and displays preset Yes/No answers, with optional prerecorded speech. No additional manual controller is required.

| Milestone | Expected output / evidence |
| --- | --- |
| 01  Acquire | Battery-powered wireless sampling, timestamped CSV, rest and prompted activation traces. |
| 02  Pilot | Explore opening/closing and rest; document placement, signal quality and repeatability; decide whether two commands are viable. |
| 03  Recognise | Compare fixed and session-calibrated thresholds on held-out trials. Only attempt SVM if pilot supports separation. |
| 04  Integrate | CoreS3 state machine: synthetic then live Python commands; YES/NO only on accepted input. Rest, uncertainty and link loss do not produce a message. Use scanning if needed. |
| 05  Evaluate | Balanced accuracy, false/missed activations, confusion matrix, task success, latency and link robustness. Compare embedded replay with Python; preserve failures. |

![Prototype roadmap](figures/rq-roadmap.png)

*Figure 2. Prototype roadmap; embedded deployment is the target.*

Expected deliverables: embedded EMG–MCI–AAC prototype, firmware/Python source, experimental logs and descriptive results, versioned rationale and ACM-style report. V3 is the laptop-free target; retain Python-assisted V2 if direct deployment is not verified. Ethics and safety checks precede testing. Keep raw physiological data off the public repository.

**Limitation — researcher self-testing and simulated access constraints.** Given the limited project timeframe, I will be the primary experimental participant (n = 1), using low-effort or deliberately incomplete voluntary movements to approximate selected motor-access constraints relevant to post-stroke aphasia with upper-limb impairment. This does not reproduce stroke-related neuromuscular changes or aphasia. The study can establish technical feasibility only; it cannot establish target-user usability, clinical effectiveness or generalisability. Future research should involve the intended users under appropriate ethical approval.

## 6. Core references and Zotero entry points

[1] Dietz, A., Wallace, S. E. & Weissling, K. (2020). Revisiting the role of augmentative and alternative communication in aphasia rehabilitation. American Journal of Speech-Language Pathology. [Source / DOI](https://doi.org/10.1044/2019_AJSLP-19-00041)

[2] Wobbrock, J. O. et al. (2011). Ability-based design: concept, principles and examples. ACM Transactions on Accessible Computing, 3(3), Article 9. [Source / DOI](https://doi.org/10.1145/1952383.1952384)

[3] López-Larraz, E. et al. (2025). Uncovering attempted movements of the paralyzed upper limb after stroke through EEG and EMG. Journal of NeuroEngineering and Rehabilitation, 22, 221. [Source / DOI](https://doi.org/10.1186/s12984-025-01687-9)

[4] Boston University STEPP Lab (2017). sEMG-based switch design. Project documentation. [Source / DOI](https://sites.bu.edu/stepplab/research/semg-based-switch-design/)

[5] Judge, S. (2025). Exploring electromyography for assistive technology: feasibility, usability and performance of a dry sensor EMG switch. Disability and Rehabilitation: Assistive Technology, 20(7), 2315–2326. [Source / DOI](https://doi.org/10.1080/17483107.2025.2501746)

[6] Eddy, E., Campbell, E., Scheme, E. & Bateman, S. (2026). Open, accurate, and calibration-free muscle-computer interfaces. CHI 2026. Bibliographic record and indexed summary; full text to verify. [Source / DOI](https://doi.org/10.1145/3772318.3790689)

[7] M5Stack. CoreS3 (K128) hardware and development documentation. [Source](https://docs.m5stack.com/en/core/CoreS3)

[8] SparkFun. MyoWare 2.0 Wireless Shield: hardware, BLE examples and safety guidance. [Source](https://learn.sparkfun.com/tutorials/getting-started-with-the-myoware-20-muscle-sensor-ecosystem/myoware-20-wireless-shield) / [BLE guide](https://learn.sparkfun.com/tutorials/getting-started-with-the-myoware-20-muscle-sensor-ecosystem/all)
