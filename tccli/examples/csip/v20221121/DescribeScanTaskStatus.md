**Example 1: 根据任务ID查询云资源配置检测任务状态**



Input: 

```
tccli csip DescribeScanTaskStatus --cli-unfold-argument  \
    --TaskID csip-main-task-5efe34711d139d81051e90d27b90cfc7
```

Output: 
```
{
    "Response": {
        "FailedReasons": [
            {
                "AppID": 1374266392,
                "Nickname": "hddi-fot-org-test",
                "Reason": "账号不存在"
            }
        ],
        "Status": "failed",
        "TaskID": "csip-main-task-5efe34711d139d81051e90d27b90cfc7",
        "RequestId": "377a112a-5923-4ddc-a4c4-e245b75cba4c"
    }
}
```

