**Example 1: 创建本地镜像资产中组件列表导出任务**



Input: 

```
tccli csip CreateLocalImageAssetComponentListExportJob --cli-unfold-argument  \
    --Filter.Filters.0.Name Name \
    --Filter.Filters.0.OperatorType 9 \
    --Filter.Filters.0.Values postgresql-15 \
    --Filter.Limit 5000000 \
    --Filter.Offset 0 \
    --MemberId mem-tencent-6f5795752f66e429
```

Output: 
```
{
    "Response": {
        "JobID": "f8ecfebd-5b01-431d-afcb-3f6489a8399c",
        "RequestId": "95750fd5-db56-45f4-b0fe-00790a6ca9e2"
    }
}
```

