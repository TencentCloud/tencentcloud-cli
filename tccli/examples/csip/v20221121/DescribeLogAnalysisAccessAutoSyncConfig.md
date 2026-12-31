**Example 1: 查询日志分析存储配置自动同步策略**



Input: 

```
tccli csip DescribeLogAnalysisAccessAutoSyncConfig --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "AccountScope": "SPECIFIED",
        "Enabled": true,
        "SourceAppId": 260199972,
        "SyncMode": 2,
        "SyncStorageLanguage": true,
        "TargetAppIds": [],
        "UpdateTime": "2026-12-22 02:15:00",
        "RequestId": "0928b194-3b16-4457-8d05-b9fae03cc3f1"
    }
}
```

