**Example 1: DescribeLogAnalysisAccessSyncTask**

查询当前运行中的日志接入配置同步任务

Input: 

```
tccli csip DescribeLogAnalysisAccessSyncTask --cli-unfold-argument  \
    --MemberId mem-*********************4e
```

Output: 
```
{
    "Response": {
        "TaskId": "c2a759ae-b092-4159-bc2a-33e562dcd638",
        "Status": 0,
        "SuccessCount": 1,
        "FailCount": 0,
        "AppIdResults": [
            {
                "AppId": 700000000001,
                "Success": true,
                "ErrMsg": ""
            }
        ],
        "ErrMsg": "",
        "RequestId": "e28dc975-6b7d-46a9-bbf9-9f27ca51b6c5"
    }
}
```

