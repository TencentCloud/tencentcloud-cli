**Example 1: 获取主观评测任务列表**



Input: 

```
tccli tione DescribeSubjectiveEvaluations --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "TotalCount": 1,
        "Evaluations": [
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
                "ResourceGroupName": "foo"
            }
        ],
        "RequestId": "requestid"
    }
}
```

