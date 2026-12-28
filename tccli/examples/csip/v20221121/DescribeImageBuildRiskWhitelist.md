**Example 1: 查询容器镜像构建指令风险白名单**



Input: 

```
tccli csip DescribeImageBuildRiskWhitelist --cli-unfold-argument  \
    --MemberId mem-12e1se11
```

Output: 
```
{
    "Response": {
        "TotalCount": 1,
        "WhiteList": [
            {
                "BuildRuleId": 1,
                "Name": "测试白名单",
                "OwnerAccountName": "多账号-管理员",
                "OwnerAppId": 260000000,
                "OwnerUin": "70000*******",
                "Remark": "测试白名单",
                "RuleId": 1,
                "RuleName": "代码应避免硬编码密码和密钥",
                "Scope": 1,
                "Status": 1,
                "UpdateTime": "2026-10-20T16:47:00+08:00"
            }
        ],
        "RequestId": "cd81f664-aded-4705-aa8b-d298779949e0"
    }
}
```

