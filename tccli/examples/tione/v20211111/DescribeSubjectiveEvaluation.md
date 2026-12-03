**Example 1: 获取主观评测详情接口**



Input: 

```
tccli tione DescribeSubjectiveEvaluation --cli-unfold-argument  \
    --TiProjectId 0 \
    --TaskId eval-sabc123x1
```

Output: 
```
{
    "Response": {
        "MainTaskId": "eval-sabc123",
        "Name": "subjective-eval",
        "Status": "COMPLETED",
        "ExecutionSeq": 1,
        "IsLatest": true,
        "ExecutionRecords": [],
        "RequestId": "requestid"
    }
}
```

