**Example 1: DescribeEvaluationComparisonModelList**



Input: 

```
tccli tione DescribeEvaluationComparisonModelList --cli-unfold-argument  \
    --Category EFFICIENCY \
    --Filters.0.Name ModelName \
    --Filters.0.Values my-model \
    --Filters.0.Negative False \
    --Filters.0.Fuzzy False \
    --Offset 0 \
    --Limit 10
```

Output: 
```
{
    "Response": {
        "Statistics": {
            "TotalTaskCount": 10,
            "CompletedTaskCount": 2,
            "EvaluatingTaskCount": 2,
            "TemplateTaskCount": 3
        },
        "TotalCount": 10,
        "Models": [
            {
                "Model": {
                    "SupplierName": "OpenAI",
                    "ModelName": "my-model",
                    "Version": "v1",
                    "GPUType": "H20"
                },
                "Categories": [
                    "QUALITY",
                    "EFFICIENCY"
                ],
                "TaskCount": 3,
                "CompletedTaskCount": 2,
                "LatestEvaluationTime": "2026-07-01T14:28:11+08:00",
                "Templates": [
                    {
                        "EvaluationTemplateId": "eval-mt1a2b3c4d",
                        "Name": "my-template",
                        "Category": "EFFICIENCY"
                    }
                ]
            }
        ],
        "RequestId": "5acfc768-9d16-4934-bfd1-959ff74a7b6f"
    }
}
```

