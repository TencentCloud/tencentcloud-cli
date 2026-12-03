**Example 1: 获取自动评测复用已有结果的执行记录候选结果**



Input: 

```
tccli tione DescribeObjectiveEvaluationReuseCandidates --cli-unfold-argument  \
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
                "DatasetName": "ceval",
                "TotalCount": 1
            }
        ],
        "Candidates": [
            {
                "MainTaskId": "eval-oabc123",
                "TaskId": "eval-oabc123x1",
                "TaskName": "objective-eval",
                "ModelName": "glm-5.1",
                "DatasetName": "ceval",
                "Status": "COMPLETED",
                "CreateTime": "2026-07-01T14:28:11+08:00",
                "EndTime": "2026-07-01T14:38:11+08:00",
                "ExecutionSeq": 1,
                "IsLatest": true,
                "Attachments": []
            }
        ],
        "RequestId": "requestid"
    }
}
```

