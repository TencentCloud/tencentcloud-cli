**Example 1: 获取性能评测详情**



Input: 

```
tccli tione DescribePerformanceEvaluation --cli-unfold-argument  \
    --TiProjectId 0 \
    --TaskId eval-pc11e3odn0tj4
```

Output: 
```
{
    "Response": {
        "PerformanceEvaluation": {
            "MainTaskId": "eval-pc11e3odn0tj4",
            "TaskId": "eval-pc11e3odn0tj4",
            "Name": "performance-eval",
            "Status": "COMPLETED",
            "ExecutionSeq": 1,
            "IsLatest": true,
            "ExecutionRecords": []
        },
        "RequestId": "requestid"
    }
}
```

