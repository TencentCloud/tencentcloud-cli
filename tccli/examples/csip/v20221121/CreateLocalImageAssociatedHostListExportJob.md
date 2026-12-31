**Example 1: 创建本地镜像关联主机资产列表导出任务**



Input: 

```
tccli csip CreateLocalImageAssociatedHostListExportJob --cli-unfold-argument  \
    --Filter.Limit 5000000 \
    --Filter.Offset 0 \
    --Id 6844 \
    --MemberId mem-tencent-6f5795752f66e429
```

Output: 
```
{
    "Response": {
        "JobID": "4416753a-1a8d-47f8-a909-a98c0875edbb",
        "RequestId": "277af2f6-e023-4dc6-af16-1d8cd73ef4e1"
    }
}
```

