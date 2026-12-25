**Example 1: 查询资源组运行中任务**



Input: 

```
tccli tione DescribeBillingResourceGroupRunningJobs --cli-unfold-argument  \
    --ResourceGroupId rsg-srld0000
```

Output: 
```
{
    "Response": {
        "RequestId": "f6ff6f76-0527-4c55-88cd-78693c15f49c",
        "ResourceGroupRunningJobInfos": [
            {
                "RunningSeconds": 17912,
                "TaskId": "ms-zlj40000-1",
                "TaskName": "test-ems",
                "TaskResourceInfos": [
                    {
                        "CpuNum": 2000,
                        "EnableRDMA": false,
                        "GpuNum": 0,
                        "GpuType": "",
                        "InstanceCount": 1,
                        "Memory": 4096
                    }
                ],
                "TaskType": "Inference"
            }
        ]
    }
}
```

