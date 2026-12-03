**Example 1: DescribeBaselineComparisonData**



Input: 

```
tccli tione DescribeBaselineComparisonData --cli-unfold-argument  \
    --BaselineIds eval-mb1a2b3c4d
```

Output: 
```
{
    "Response": {
        "EvaluationSets": [
            {
                "Key": {
                    "Category": "EFFICIENCY",
                    "EvaluationSetId": "eval-ms1a2b3c4d",
                    "EvaluationSetName": "my-evalset",
                    "ConfigName": "并发10-短文本"
                },
                "IsCommon": true,
                "DefaultSelected": true,
                "MetricOptions": [
                    {
                        "Name": "TTFT(s)",
                        "Unit": "不适用",
                        "DefaultSelected": true
                    }
                ]
            }
        ],
        "MetricPoints": [
            {
                "BaselineId": "eval-mb1a2b3c4d",
                "Model": {
                    "SupplierName": "OpenAI",
                    "ModelName": "my-model",
                    "Version": "v1",
                    "GPUType": "H20"
                },
                "EvaluationSet": {
                    "Category": "EFFICIENCY",
                    "EvaluationSetId": "eval-ms1a2b3c4d",
                    "EvaluationSetName": "my-evalset",
                    "ConfigName": "并发10-短文本"
                },
                "MetricName": "TTFT(s)",
                "Value": 0.85,
                "Unit": "不适用",
                "IsInvalid": false
            }
        ],
        "RequestId": "5acfc768-9d16-4934-bfd1-959ff74a7b6f"
    }
}
```

