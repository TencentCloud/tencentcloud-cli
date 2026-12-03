**Example 1: DescribeEvaluationTemplateList**



Input: 

```
tccli tione DescribeEvaluationTemplateList --cli-unfold-argument  \
    --TiProjectId 0 \
    --Offset 0 \
    --Limit 1
```

Output: 
```
{
    "Response": {
        "EvaluationTemplateList": [
            {
                "AdministratorList": [],
                "Category": "QUALITY",
                "CreateTime": "2026-04-27T02:15:13Z",
                "Creator": {
                    "SubUin": "************",
                    "SubUinName": "*********"
                },
                "Description": "",
                "EvaluationSetList": [
                    {
                        "AdministratorList": [],
                        "Category": "",
                        "CreateTime": "",
                        "Dataset": {
                            "DatasetMetricsId": "",
                            "FileRelativePaths": [],
                            "GooseFSxClientClusterId": "",
                            "Id": "aime2024",
                            "InferParam": "",
                            "InferredForModels": [],
                            "JudgingFrameworkEnvs": [
                                {
                                    "Name": "TOLERATE_FAILURES",
                                    "Value": "1"
                                }
                            ],
                            "MetricNames": [
                                "Accuracy"
                            ],
                            "Name": "",
                            "Path": "",
                            "Type": "BUILT_IN_OBJDS"
                        },
                        "Description": "解答30道高难度数学题，考察代数、几何、数论、组合数学等领域的深度理解和创造性解题能力",
                        "EvaluationSetId": "aime2024",
                        "KeywordList": [
                            "数学"
                        ],
                        "Mode": "INFER_EVALUATE",
                        "Name": "AIME2024",
                        "PerformanceEvaluationMetricNameList": [],
                        "ResourceRemark": "",
                        "Source": "BUILT_IN",
                        "UpdateTime": ""
                    }
                ],
                "EvaluationSetReferenceList": [
                    {
                        "Dataset": {
                            "DatasetMetricsId": "",
                            "FileRelativePaths": [],
                            "GooseFSxClientClusterId": "",
                            "Id": "aime2024",
                            "InferParam": "",
                            "InferredForModels": [],
                            "JudgingFrameworkEnvs": [
                                {
                                    "Name": "TOLERATE_FAILURES",
                                    "Value": "1"
                                }
                            ],
                            "MetricNames": [
                                "Accuracy"
                            ],
                            "Name": "",
                            "Path": "",
                            "Type": "BUILT_IN_OBJDS"
                        },
                        "EvaluationSetId": "aime2024",
                        "Source": "BUILT_IN"
                    }
                ],
                "EvaluationTemplateId": "eval-**************",
                "Name": "*******",
                "PerformanceEvaluationConfigList": [],
                "Repetition": 1,
                "UpdateTime": "2026-04-27T02:15:13Z"
            }
        ],
        "TotalCount": 47,
        "RequestId": "86473412-7a23-463a-bf36-4f3a511d079d"
    }
}
```

