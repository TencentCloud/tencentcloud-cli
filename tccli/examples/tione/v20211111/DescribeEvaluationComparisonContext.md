**Example 1: DescribeEvaluationComparisonContext**



Input: 

```
tccli tione DescribeEvaluationComparisonContext --cli-unfold-argument  \
    --Models.0.SupplierName OpenAI \
    --Models.0.ModelName my-model \
    --Models.0.Version v1 \
    --Models.0.GPUType H20
```

Output: 
```
{
    "Response": {
        "ModelTemplates": [
            {
                "Model": {
                    "SupplierName": "OpenAI",
                    "ModelName": "my-model",
                    "Version": "v1",
                    "GPUType": "H20"
                },
                "Templates": [
                    {
                        "EvaluationTemplateId": "eval-mt1a2b3c4d",
                        "Name": "my-template",
                        "Category": "EFFICIENCY"
                    }
                ]
            }
        ],
        "TaskGroups": [
            {
                "Model": {
                    "SupplierName": "OpenAI",
                    "ModelName": "my-model",
                    "Version": "v1",
                    "GPUType": "H20"
                },
                "Category": "EFFICIENCY",
                "Template": {
                    "EvaluationTemplateId": "eval-mt1a2b3c4d",
                    "Name": "my-template",
                    "Category": "EFFICIENCY"
                },
                "CurrentTask": {
                    "TaskId": "eval-p1a2b3c4d",
                    "MainTaskId": "eval-p1a2b3c4e",
                    "ModelIndex": 0,
                    "Model": {
                        "SupplierName": "OpenAI",
                        "ModelName": "my-model",
                        "Version": "v1",
                        "GPUType": "H20"
                    },
                    "Category": "EFFICIENCY",
                    "EvaluationTemplateId": "eval-mt1a2b3c4d",
                    "EvaluationTemplateName": "my-template",
                    "TaskName": "my-perf-eval",
                    "EndTime": "2026-07-01T14:28:11+08:00",
                    "ExecutionSeq": 1
                },
                "Tasks": [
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
                        "Category": "EFFICIENCY",
                        "EvaluationTemplateId": "eval-mt1a2b3c4d",
                        "EvaluationTemplateName": "my-template",
                        "TaskName": "my-perf-eval",
                        "EndTime": "2026-07-01T14:28:11+08:00",
                        "ExecutionSeq": 1
                    }
                ]
            }
        ],
        "EvaluationSets": [
            {
                "Key": {
                    "Category": "EFFICIENCY",
                    "EvaluationSetId": "eval-ms1a2b3c4d",
                    "EvaluationSetName": "my-evalset",
                    "ConfigName": "并发10-短文本"
                },
                "MetricOptions": [
                    {
                        "Name": "TTFT(s)",
                        "Unit": ""
                    }
                ],
                "IsCommon": true,
                "DefaultSelected": true
            }
        ],
        "RequestId": "5acfc768-9d16-4934-bfd1-959ff74a7b6f"
    }
}
```

