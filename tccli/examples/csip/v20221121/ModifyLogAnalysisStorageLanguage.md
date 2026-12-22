**Example 1: 修改日志分析存储语言配置**



Input: 

```
tccli csip ModifyLogAnalysisStorageLanguage --cli-unfold-argument  \
    --StorageLanguageList.0.AppId 260199972 \
    --StorageLanguageList.0.Language en \
    --StorageLanguageList.0.Product csip_soc \
    --MemberId mem-**********************70
```

Output: 
```
{
    "Response": {
        "ReturnCode": 0,
        "ReturnMessage": "success",
        "RequestId": "35899a43-aa5c-4dad-8f9f-c9207d684756"
    }
}
```

