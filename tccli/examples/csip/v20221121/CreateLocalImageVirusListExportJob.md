**Example 1: 创建本地镜像木马病毒列表导出任务**



Input: 

```
tccli csip CreateLocalImageVirusListExportJob --cli-unfold-argument  \
    --Filter.Filters.0.Name FileName \
    --Filter.Filters.0.OperatorType 9 \
    --Filter.Filters.0.Values specimen_5e603a1984f404d3cf9b95031ee670c1 \
    --Filter.Limit 5000000 \
    --Filter.Offset 0 \
    --MemberId mem-tencent-6f5795752f66e429 \
    --Save 1
```

Output: 
```
{
    "Response": {
        "JobID": "553c8a4a-243b-4b78-aee9-3964021ae9ec",
        "RequestId": "8f366461-dcb4-44b3-8f25-3a31e8a6b904"
    }
}
```

