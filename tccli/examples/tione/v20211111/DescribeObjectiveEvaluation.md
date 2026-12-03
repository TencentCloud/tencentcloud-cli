**Example 1: 获取客观评测详情接口**



Input: 

```
tccli tione DescribeObjectiveEvaluation --cli-unfold-argument  \
    --TiProjectId 0 \
    --TaskId eval-oabc123x1
```

Output: 
```
{
    "Response": {
        "MainTaskId": "eval-oabc123",
        "Name": "objective-eval",
        "Status": "COMPLETED",
        "ExecutionSeq": 1,
        "IsLatest": true,
        "ExecutionRecords": [],
        "RequestId": "requestid"
    }
}
```

