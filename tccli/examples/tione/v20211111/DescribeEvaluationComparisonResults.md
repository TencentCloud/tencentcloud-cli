**Example 1: DescribeEvaluationComparisonResults**



Input: 

```
tccli tione DescribeEvaluationComparisonResults --cli-unfold-argument  \
    --Selections.0.TaskId eval-p1a2b3c4d \
    --Selections.0.ModelIndex 0 \
    --Selections.0.EvaluationSetSelections.0.EvaluationSet.Category EFFICIENCY \
    --Selections.0.EvaluationSetSelections.0.EvaluationSet.EvaluationSetId eval-ms1a2b3c4d \
    --Selections.0.EvaluationSetSelections.0.EvaluationSet.EvaluationSetName my-evalset \
    --Selections.0.EvaluationSetSelections.0.EvaluationSet.ConfigName 并发10-短文本 \
    --Selections.0.EvaluationSetSelections.0.MetricNames TTFT(s)
```

Output: 
```
{
    "Response": {
        "Results": [
            {
                "TaskId": "eval-p1a2b3c4d",
                "MainTaskId": "eval-p1a2b3c4e",
                "ModelIndex": 0,
                "Model": {
                    "SupplierName": "OpenAI",
                    "ModelName": "my-model",
                    "Version": "v1",
                    "GPUType": "H20"
                },
                "EvaluationSetResults": [
                    {
                        "EvaluationSet": {
                            "Category": "EFFICIENCY",
                            "EvaluationSetId": "eval-ms1a2b3c4d",
                            "EvaluationSetName": "my-evalset",
                            "ConfigName": "并发10-短文本"
                        },
                        "Metrics": [
                            {
                                "MetricName": "TTFT(s)",
                                "Value": 0.85,
                                "Unit": "",
                                "IsInvalid": false
                            }
                        ]
                    }
                ]
            }
        ],
        "RequestId": "5acfc768-9d16-4934-bfd1-959ff74a7b6f"
    }
}
```

