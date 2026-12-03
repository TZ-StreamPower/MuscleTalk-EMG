# RMMS research reference — v0.2.0

**Status:** Pre-pilot update, dated 2 December 2026. These documents describe the approved design direction and proposed experimental protocol, not validated hardware or experimental findings.

## Reading order

1. [Research question and hypotheses](research-question-and-hypotheses.md) — short reference for development and experimental evaluation.
2. [Experimental design](experimental-design.md) — detailed protocol, hardware, evaluation, safety and limitations.
3. [Research question development](research-question-development.md) — project manifesto, design rationale, literature and remaining evidence gaps.
4. [Project Update Report #2](project-update-02.md) — design decision, transition from v0.1.0 and implementation milestones.

The full Markdown documents are transcriptions of the corresponding v0.2.0 Word files, with the embedded diagrams and hyperlinks retained. The short reference is a derivative of the formal protocol, not a new protocol.

## Integration notes for developers

- Treat v0.2.0 as the current pre-pilot reference; retain earlier versions as historical records. Do not silently change the RQ, H1–H3, sampling plan or decision gate.
- The output is a minimal CoreS3-based binary AAC system, not Grid 3 or a full AAC application. Python is retained for development and analysis.
- Separate signal validation, communication validation and embedded deployment. Do not claim BLE interoperability or gesture separability before testing.
- If other repository files conflict with this reference, propose a documentation-only change and record the decision before changing implementation.
- Public repository: no raw physiological recordings, participant identifiers, credentials or confidential materials. Do not fabricate results.
