**Example 1: 查询本地镜像资产中组件列表**



Input: 

```
tccli csip DescribeLocalImageAssetComponentList --cli-unfold-argument  \
    --Filter.Limit 20 \
    --Filter.Offset 0 \
    --MemberId mem-tencent-1eea1069187aa5a6
```

Output: 
```
{
    "Response": {
        "ComponentList": [
            {
                "AffectedLocalImageCount": 1,
                "FirstFoundTime": "2026-12-01T05:30:01+08:00",
                "Id": "181",
                "LatestFoundTime": "2026-12-01T11:41:33+08:00",
                "Name": "setuptools",
                "OwnerAccountName": "成*******1",
                "OwnerAppId": 260000000,
                "OwnerUin": "70000*******",
                "Type": "APP_COMPONENT",
                "Version": "39.2.0"
            }
        ],
        "TotalCount": 329,
        "RequestId": "45cdad16-81a4-4f5e-b23b-880e2f23914d"
    }
}
```

