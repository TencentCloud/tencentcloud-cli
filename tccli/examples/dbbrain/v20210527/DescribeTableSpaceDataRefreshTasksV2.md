**Example 1: 查询实时更新数据库表空间任务状态**



Input: 

```
tccli dbbrain DescribeTableSpaceDataRefreshTasksV2 --cli-unfold-argument  \
    --Product mysql \
    --InstanceId cdb-rgzj2g0s \
    --AsyncRequestIds 43581944
```

Output: 
```
{
    "Response": {
        "Tasks": [
            {
                "AsyncRequestId": 43581944,
                "CreateTime": "2026-12-02 16:19:29",
                "EndTime": "2026-12-02 16:19:31",
                "InstanceId": "cdb-rgzj2g0s",
                "InternalTaskStatus": "finished",
                "Item": "{\"schema\":\"tc_149\",\"tables\":[\"tc_149\"],\"EndTime\":\"2026-12-02 16:19:29\",\"StartTime\":\"2026-12-02 16:18:29\"}",
                "Progress": 100,
                "StartTime": "2026-12-02 16:19:30",
                "TaskStatus": "finished"
            }
        ],
        "TotalCount": 1,
        "RequestId": "2965255b-55e9-498e-b42a-5ff4b82f098f"
    }
}
```

