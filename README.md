# AI Infrastructure Anomaly Detection

## Overview

This assinment analyzes infrastructure-level metrics to identify inefficient or potentially risky resource behavior.

The focus is not only on detecting anomalies, but also on explaining the reasoning behind each decision and suggesting practical actions.

-----------------------------------------------------------------------------------------------------------------------------------------

## Approach

The system uses a rule-based approach to simulate reasoning over infrastructure signals such as CPU, memory, and network usage.

This approach was selected because it is:

* Interpretable and transparent
* Easy to validate and debug
* Independent of training data

Each decision is derived from explicit patterns that reflect common real-world scenarios.

-----------------------------------------------------------------------------------------------------------------------------------------


## Detection Logic

The system identifies anomalies based on the following patterns:

### Over-Provisioned

Low CPU usage combined with relatively high memory usage suggests inefficient resource allocation.

### Under-Provisioned

High CPU usage with peak saturation indicates that the resource is under heavy load and may not scale.

### Network Anomaly

High network activity with low CPU usage may indicate unusual external traffic or unexpected behavior.

-----------------------------------------------------------------------------------------------------------------------------------------


## Security Considerations

Resources that are both:

* Internet-facing
* Have an attached identity

are flagged as potential risks due to increased exposure and possible privilege misuse.

---

## Output Structure

Each resource is analyzed and returned as structured JSON including:

* Anomaly detection result
* Type of anomaly
* Reasoning explanation
* Suggested action
* Confidence score
* Optional security note

-----------------------------------------------------------------------------------------------------------------------------------------


## Environment Setup (using uv)

The project environment was initialized using **uv**, a modern Python package manager and environment tool.

This ensures:

* Clean and isolated environment
* Fast dependency installation
* Reproducible setup

To set up the project:

```bash
uv init
uv add python-dotenv
```

-----------------------------------------------------------------------------------------------------------------------------------------


## How to Run

After setting up the environment:

```bash
python main.py
```

-----------------------------------------------------------------------------------------------------------------------------------------


## Alternative Setup (pip)

If uv is not available, you can use pip:

```bash
pip install python-dotenv
python main.py
```

-----------------------------------------------------------------------------------------------------------------------------------------


## Trade-offs

**Advantages:**

* Simple and fast execution
* Fully explainable decisions
* No dependency on training data

**Limitations:**

* Static rules
* Limited ability to capture complex patterns
* Requires manual updates for new scenarios

-----------------------------------------------------------------------------------------------------------------------------------------


## Future Improvements (Hybrid + LLM)

The current system relies on rule-based logic for deterministic and reliable anomaly detection.

As an extension, a hybrid approach can be introduced by integrating an LLM (Large Language Model) into the reasoning layer.

In this design:

* Rule-based logic remains responsible for anomaly detection (decision layer)
* The LLM is used to generate richer, more context-aware explanations (reasoning layer)

This separation ensures:

* High reliability in decisions
* Improved explanation quality
* Better handling of ambiguous or incomplete signals

This approach aligns with modern AI system design, where LLMs are used to enhance reasoning and explanation rather than replace core decision logic.


-----------------------------------------------------------------------------------------------------------------------------------------


## Sample Output

```json
{
  "resource_id": "i-1",
  "is_anomalous": true,
  "anomaly_type": "over_provisioned",
  "reason": "Low CPU usage with relatively high memory usage indicates inefficient allocation.",
  "suggested_action": "Consider downsizing the instance.",
  "confidence": 0.8,
  "security_note": "Internet-facing resource with attached identity may increase attack surface."
}
```

-----------------------------------------------------------------------------------------------------------------------------------------


## Conclusion

This project demonstrates how structured reasoning can be applied to infrastructure monitoring problems.

The focus is on clarity, explainability, and practical decision-making rather than complexity.
