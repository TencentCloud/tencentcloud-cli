**Example 1: 查询数据源操作掩码**



Input: 

```
tccli bdrc DescribeFileBackupSourcesDeniedActions --cli-unfold-argument  \
    --BackupSourceIds bs-qs1rkuuc
```

Output: 
```
{
    "Response": {
        "BackupSourceDeniedActionSet": [
            {
                "BackupSourceId": "bs-qs1rkuuc",
                "DeniedActions": [
                    {
                        "Action": "CreateFileBackup",
                        "Code": "ResourceNotFound.AgentNotInstalled",
                        "Message": "Agent is not online on the backup source, please install or start the agent first"
                    }
                ]
            }
        ],
        "RequestId": "5792634c-edfc-49a0-b56c-0d67728e5df7"
    }
}
```

