**Example 1: 创建本地镜像资产列表导出任务**



Input: 

```
tccli csip CreateLocalImageAssetListExportJob --cli-unfold-argument  \
    --ExportName zz_bug167037646_pos \
    --Filter.Filters.0.Name Id \
    --Filter.Filters.0.Values 2735 \
    --Filter.Filters.0.OperatorType 7 \
    --Filter.Limit 5 \
    --Filter.Offset 0
```

Output: 
```
{
    "Response": {
        "JobID": "49b9697c-7898-4b27-9193-ca5edf870f0c",
        "RequestId": "12333306-22d8-46f9-8041-62c2bda6ff7b"
    }
}
```

