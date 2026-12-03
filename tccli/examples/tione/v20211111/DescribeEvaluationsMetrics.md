**Example 1: 获取评测任务对应的所有评测指标**



Input: 

```
tccli tione DescribeEvaluationsMetrics --cli-unfold-argument  \
    --TaskIds eval-oaueyozh60jnk
```

Output: 
```
{
    "Response": {
        "EvaluationModelMetrics": [
            {
                "ModelMetrics": [
                    {
                        "DatasetScores": [
                            {
                                "DatasetIndex": 1,
                                "DatasetName": "ARC-c",
                                "DatasetScore": 0.3073,
                                "DatasetType": "BUILTIN",
                                "DatasetWeight": 0.2,
                                "FailureCode": "",
                                "FailureReason": "",
                                "IsScoreInvalid": false,
                                "MetricsAndWeights": [
                                    {
                                        "Metric": {
                                            "IsInvalid": false,
                                            "Name": "准确率",
                                            "Value": 0.3073
                                        },
                                        "Weight": 1
                                    }
                                ],
                                "Status": "COMPLETED"
                            },
                            {
                                "DatasetIndex": 2,
                                "DatasetName": "ARC-e",
                                "DatasetScore": 0.7937000000000001,
                                "DatasetType": "BUILTIN",
                                "DatasetWeight": 0.2,
                                "FailureCode": "",
                                "FailureReason": "",
                                "IsScoreInvalid": false,
                                "MetricsAndWeights": [
                                    {
                                        "Metric": {
                                            "IsInvalid": false,
                                            "Name": "准确率",
                                            "Value": 0.7937000000000001
                                        },
                                        "Weight": 1
                                    }
                                ],
                                "Status": "COMPLETED"
                            },
                            {
                                "DatasetIndex": 3,
                                "DatasetName": "MMLU",
                                "DatasetScore": 0.5827350877192984,
                                "DatasetType": "BUILTIN",
                                "DatasetWeight": 0.2,
                                "FailureCode": "",
                                "FailureReason": "",
                                "IsScoreInvalid": false,
                                "MetricsAndWeights": [
                                    {
                                        "Metric": {
                                            "IsInvalid": false,
                                            "Name": "准确率",
                                            "Value": 0.5827350877192984
                                        },
                                        "Weight": 1
                                    }
                                ],
                                "Status": "COMPLETED"
                            },
                            {
                                "DatasetIndex": 4,
                                "DatasetName": "MMLU-PRO BIOLOGY",
                                "DatasetScore": 0.6283,
                                "DatasetType": "BUILTIN",
                                "DatasetWeight": 0.2,
                                "FailureCode": "",
                                "FailureReason": "",
                                "IsScoreInvalid": false,
                                "MetricsAndWeights": [
                                    {
                                        "Metric": {
                                            "IsInvalid": false,
                                            "Name": "准确率",
                                            "Value": 0.6283
                                        },
                                        "Weight": 1
                                    }
                                ],
                                "Status": "COMPLETED"
                            },
                            {
                                "DatasetIndex": 5,
                                "DatasetName": "MMLU-PRO PHILOSOPHY",
                                "DatasetScore": 0.51005,
                                "DatasetType": "BUILTIN",
                                "DatasetWeight": 0.2,
                                "FailureCode": "",
                                "FailureReason": "",
                                "IsScoreInvalid": false,
                                "MetricsAndWeights": [
                                    {
                                        "Metric": {
                                            "IsInvalid": false,
                                            "Name": "准确率",
                                            "Value": 0.51005
                                        },
                                        "Weight": 1
                                    }
                                ],
                                "Status": "COMPLETED"
                            }
                        ],
                        "FirstCompletionTime": "2025-10-10T11:11:44+08:00",
                        "IsScoreInvalid": false,
                        "ModelIndex": 1,
                        "ModelName": "test-Token",
                        "ModelScore": 0.5644170175438598
                    }
                ]
            }
        ],
        "RequestId": "c0526bdd-32b6-46ba-9c2c-867721e06d3a"
    }
}
```

