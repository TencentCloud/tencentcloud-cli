**Example 1: 查询容器镜像敏感文件白名单**



Input: 

```
tccli csip DescribeImageSensitiveFileWhitelist --cli-unfold-argument  \
    --MemberId mem-12e1se11
```

Output: 
```
{
    "Response": {
        "TotalCount": 1,
        "WhiteList": [
            {
                "Md5": "615fbab***************3253ebba3c",
                "Name": "测试规则",
                "OwnerAccountName": "****管理员",
                "OwnerAppId": 260000000,
                "OwnerUin": "70000*******",
                "Remark": "测试规则",
                "RuleId": 1,
                "Scope": 1,
                "Status": 1,
                "UpdateTime": "2026-10-08T16:27:41+08:00"
            }
        ],
        "RequestId": "e7a91add-d1ac-4ef3-b34b-dae8288bd1d9"
    }
}
```

