import json
from dotenv import load_dotenv
import os

### Load environment variables (API keys, etc) from .env file
load_dotenv()


def analyze_resource(resource):
    cpu_avg = resource["cpu_avg"]
    cpu_p95 = resource["cpu_p95"]
    memory = resource["memory_avg"]
    network = resource["network_pct"]
    internet = resource["internet_facing"]
    identity = resource["identity_attached"]

    result = {
        "resource_id": resource["resource_id"],
        "is_anomalous": False,
        "anomaly_type": None,
        "reason": "",
        "suggested_action": "",
        "confidence": 0.5,
        "security_note": None
    }

    ## Here we based on  rule *1*: Over provisioned
    if cpu_avg < 10 and memory > 60:
        result["is_anomalous"] = True
        result["anomaly_type"] = "over_provisioned"
        result["reason"] = "Low CPU usage with relatively high memory usage indicates inefficient allocation."
        result["suggested_action"] = "Consider downsizing the instance."
        result["confidence"] = 0.8

    ## Rule *2*: Under provisioned
    elif cpu_avg > 80 and cpu_p95 > 95:
        result["is_anomalous"] = True
        result["anomaly_type"] = "under_provisioned"
        result["reason"] = "Consistently high CPU usage with peak saturation suggests the instance is under heavy load."
        result["suggested_action"] = "Consider upgrading the instance or scaling horizontally."
        result["confidence"] = 0.85

    ## Rule *3*: Network anomaly
    elif network > 70 and cpu_avg < 30:
        result["is_anomalous"] = True
        result["anomaly_type"] = "network_anomaly"
        result["reason"] = "High network usage with low CPU may indicate abnormal traffic or external requests."
        result["suggested_action"] = "Investigate traffic sources and monitor for potential abuse."
        result["confidence"] = 0.7

    ## Security rule (no anomaly)
    if internet and identity:
        result["security_note"] = "Internet-facing resource with attached identity may increase attack surface."

    return result


def run_analysis(data):
    results = []
    for resource in data:
        analyzed = analyze_resource(resource)
        results.append(analyzed)
    return results


if __name__ == "__main__":
    sample_data = [
        {
            "resource_id": "i-1",
            "cpu_avg": 2,
            "cpu_p95": 5,
            "memory_avg": 70,
            "network_pct": 10,
            "internet_facing": True,
            "identity_attached": True
        },
        {
            "resource_id": "i-2",
            "cpu_avg": 85,
            "cpu_p95": 98,
            "memory_avg": 40,
            "network_pct": 60,
            "internet_facing": False,
            "identity_attached": False
        },
        {
            "resource_id": "i-3",
            "cpu_avg": 15,
            "cpu_p95": 25,
            "memory_avg": 30,
            "network_pct": 85,
            "internet_facing": True,
            "identity_attached": False
        },
        {
            "resource_id": "i-4",
            "cpu_avg": 50,
            "cpu_p95": 60,
            "memory_avg": 50,
            "network_pct": 20,
            "internet_facing": False,
            "identity_attached": True
        },
        {
            "resource_id": "i-5",
            "cpu_avg": 5,
            "cpu_p95": 10,
            "memory_avg": 80,
            "network_pct": 5,
            "internet_facing": True,
            "identity_attached": True
        }
    ]

    results = run_analysis(sample_data)

    print(json.dumps(results, indent=2))

def main():
    print("Hello from sentinelops-assignment!")


if __name__ == "__main__":
    main()
