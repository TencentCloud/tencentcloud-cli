**Example 1: 修改日志分析存储配置自动同步策略**



Input: 

```
tccli csip ModifyLogAnalysisAccessAutoSyncConfig --cli-unfold-argument  \
    --Enabled True \
    --SourceAppId 260199972 \
    --AccountScope SPECIFIED \
    --SyncMode 2 \
    --SyncStorageLanguage True
```

Output: 
```
{
    "Response": {
        "Msg": "success",
        "Result": 0,
        "RequestId": "0432d679-06c8-4642-9826-83409ee2844b"
    }
}
```

