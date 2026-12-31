**Example 1: 创建本地镜像关联容器资产导出任务**



Input: 

```
tccli csip CreateLocalImageAssociatedContainerListExportJob --cli-unfold-argument  \
    --Filter.Filters.0.Name ContainerId \
    --Filter.Filters.0.OperatorType 9 \
    --Filter.Filters.0.Values c34fafb222f94ba2ce881e6e24dca9128b8bb12638f34818122242449dffe007 \
    --Filter.Limit 5000000 \
    --Filter.Offset 0 \
    --Id 1091085 \
    --MemberId mem-tencent-54213b157ddf7170
```

Output: 
```
{
    "Response": {
        "JobID": "800b5c45-9227-42b0-b319-e48756187bb3",
        "RequestId": "edcd54fb-66e9-40df-b503-20c34bae44f0"
    }
}
```

