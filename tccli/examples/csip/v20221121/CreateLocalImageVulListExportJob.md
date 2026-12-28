**Example 1: 创建本地镜像漏洞列表导出任务**



Input: 

```
tccli csip CreateLocalImageVulListExportJob --cli-unfold-argument  \
    --Filter.Filters.0.Name Id \
    --Filter.Filters.0.OperatorType 7 \
    --Filter.Filters.0.Values 2527 \
    --Filter.Limit 5000000 \
    --Filter.Offset 0 \
    --MemberId mem-tencent-6f5795752f66e429
```

Output: 
```
{
    "Response": {
        "JobID": "b1341755-1504-4da0-9f2f-8163d84e725b",
        "RequestId": "d214b365-f6ec-46b1-a8b8-de85f86aaae9"
    }
}
```

