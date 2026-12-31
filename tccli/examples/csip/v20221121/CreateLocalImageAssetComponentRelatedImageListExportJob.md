**Example 1: 创建本地镜像组件关联镜像列表导出任务**



Input: 

```
tccli csip CreateLocalImageAssetComponentRelatedImageListExportJob --cli-unfold-argument  \
    --Filter.Filters.0.Name ImageName \
    --Filter.Filters.0.OperatorType 9 \
    --Filter.Filters.0.Values ccr.ccs.tencentyun.com/csip/openclaw:latest \
    --Filter.Offset 0 \
    --Id 15448402 \
    --MemberId mem-tencent-6f5795752f66e429
```

Output: 
```
{
    "Response": {
        "JobID": "deac548b-3816-46ca-bb00-5012403acab2",
        "RequestId": "93eeaf8c-1100-4fdb-b8d7-3add23a39b16"
    }
}
```

