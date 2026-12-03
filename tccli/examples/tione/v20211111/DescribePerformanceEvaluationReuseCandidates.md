**Example 1: 获取性能评测复用已有结果的执行记录候选结果**



Input: 

```
tccli tione DescribePerformanceEvaluationReuseCandidates --cli-unfold-argument  \
    --TiProjectId 0 \
    --Filters.0.Name Status \
    --Filters.0.Values COMPLETED \
    --Offset 0 \
    --Limit 20
```

Output: 
```
{
    "Response": {
        "TotalTaskCount": 1,
        "CountsByDataset": [
            {
                "DatasetName": "perf-short-text",
                "TotalCount": 1
            }
        ],
        "Candidates": [
            {
                "MainTaskId": "eval-pc11e3odn0tj4",
                "TaskId": "eval-pc11e3odn0tj4",
                "TaskName": "performance-eval",
                "ModelName": "glm-5.1",
                "DatasetName": "并发10-短文本",
                "Status": "COMPLETED",
                "CreateTime": "2026-07-01T14:28:11+08:00",
                "EndTime": "2026-07-01T14:38:11+08:00",
                "ExecutionSeq": 1,
                "IsLatest": true,
                "Metrics": []
            }
        ],
        "RequestId": "requestid"
    }
}
```

