**Example 1: 查询本地镜像敏感文件白名单**



Input: 

```
tccli csip DescribeLocalImageSensitiveFileWhitelist --cli-unfold-argument  \
    --Filter.Limit 20 \
    --Filter.Offset 0 \
    --MemberId mem-tencent-6f5795752f66e429
```

Output: 
```
{
    "Response": {
        "TotalCount": 1,
        "WhiteList": [
            {
                "Md5": "12c434dfe5220101c5244a430d32b1d3",
                "Name": "",
                "OwnerAccountName": "多*****员",
                "OwnerAppId": 260000000,
                "OwnerUin": "70000*******",
                "Remark": "",
                "RuleId": 43,
                "Scope": 1,
                "Status": 0,
                "UpdateTime": "2026-11-22T20:06:37+08:00"
            }
        ],
        "RequestId": "42a068ba-e9a9-41c3-ab03-2516f0615f9a"
    }
}
```

