**Example 1: DescribeLatestComparisonEvaluations**



Input: 

```
tccli tione DescribeLatestComparisonEvaluations --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "ObjectiveEvaluations": [
            {
                "TaskId": "foo",
                "Name": "foo",
                "Progress": 0,
                "Status": "foo",
                "FailureReason": "foo",
                "CreateTime": "foo",
                "ChargeType": "foo",
                "ResourceGroupId": "foo",
                "Resources": {
                    "Cpu": 1,
                    "Memory": 1,
                    "Gpu": 1,
                    "GpuType": "foo",
                    "RealGpu": 1,
                    "RealGpuDetailSet": [
                        {
                            "Name": "foo",
                            "Value": 1
                        }
                    ]
                },
                "InstanceType": "foo",
                "ResourceGroupName": "foo",
                "FailureCode": "foo",
                "BillingInfo": "foo",
                "BusinessStatus": "foo",
                "Models": [
                    {
                        "ModelCFSConfig": {
                            "Id": "foo",
                            "Path": "foo"
                        },
                        "InferParam": "foo"
                    }
                ],
                "Datasets": [
                    {
                        "Id": "foo",
                        "Path": "foo"
                    }
                ],
                "EvaluationSuites": [
                    "mmlu"
                ]
            }
        ],
        "SubjectiveEvaluations": [
            {
                "TaskId": "xyz",
                "Name": "foo",
                "Progress": 0,
                "Status": "foo",
                "FailureReason": "foo",
                "CreateTime": "foo",
                "ChargeType": "foo",
                "ResourceGroupId": "foo",
                "Resources": {
                    "Cpu": 1,
                    "Memory": 1,
                    "Gpu": 1,
                    "GpuType": "foo",
                    "RealGpu": 1,
                    "RealGpuDetailSet": [
                        {
                            "Name": "foo",
                            "Value": 1
                        }
                    ]
                },
                "InstanceType": "foo",
                "ResourceGroupName": "foo",
                "FailureCode": "foo",
                "BillingInfo": "foo",
                "BusinessStatus": "foo",
                "Models": [
                    {
                        "ModelCFSConfig": {
                            "Id": "foo",
                            "Path": "foo"
                        },
                        "PublicAlgo": {
                            "GroupName": "foo",
                            "PublicAlgoVersionId": "foo",
                            "Version": "foo",
                            "PublicAlgoGroupId": "foo"
                        },
                        "InferParam": "foo"
                    }
                ],
                "Datasets": [
                    {
                        "Id": "foo",
                        "Path": "foo"
                    }
                ]
            }
        ],
        "RequestId": "requestid"
    }
}
```

