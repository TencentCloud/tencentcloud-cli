**Example 1: DescribeBaselineComparisonOverview**



Input: 

```
tccli tione DescribeBaselineComparisonOverview --cli-unfold-argument  \
    --Filters.0.Name Name \
    --Filters.0.Negative False \
    --Filters.0.Fuzzy False
```

Output: 
```
{
    "Response": {
        "ModelCount": 1,
        "BaselineCount": 2,
        "EvaluationSetCount": 3,
        "MetricCount": 6,
        "Models": [
            {
                "Model": {
                    "SupplierName": "OpenAI",
                    "ModelName": "my-model",
                    "Version": "v1",
                    "GPUType": "H20"
                },
                "Baselines": [
                    {
                        "BaselineId": "eval-mb1a2b3c4d",
                        "Name": "my-baseline",
                        "Category": "EFFICIENCY",
                        "UpdateTime": "2026-07-01T14:28:11+08:00"
                    }
                ]
            }
        ],
        "RequestId": "5acfc768-9d16-4934-bfd1-959ff74a7b6f"
    }
}
```

