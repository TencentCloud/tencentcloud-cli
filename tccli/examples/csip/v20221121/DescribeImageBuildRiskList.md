**Example 1: 查询镜像构建指令风险列表**



Input: 

```
tccli csip DescribeImageBuildRiskList --cli-unfold-argument  \
    --MemberId mem-12e1se11
```

Output: 
```
{
    "Response": {
        "BuildRiskList": [
            {
                "AffectedCICDImageCount": 0,
                "AffectedRegistryImageCount": 1,
                "Description": "应用程序代码中不应硬编码密码或密钥。将密码、API 密钥或其他敏感凭证直接写入代码会带来严重安全风险：代码上传到版本控制系统后，攻击者可获取敏感信息访问数据库或第三方服务。硬编码的凭证难以轮换，也增加运维复杂度。正确做法是使用密钥管理服务存储敏感信息，通过文件挂载或运行时注入提供给应用程序。",
                "FirstFoundTime": "2026-10-17T03:40:04+08:00",
                "Id": 1078,
                "ImageId": 1515,
                "Instruction": "ENV RSYNC_PASSWORD=***********",
                "LatestFoundTime": "2026-10-19T03:44:04+08:00",
                "LayerId": "",
                "LayerIndex": 7,
                "Level": "HIGH",
                "RuleId": 1,
                "RuleName": "代码应避免硬编码密码和密钥"
            }
        ],
        "TotalCount": 1349,
        "RequestId": "3a014576-1980-40ca-b533-b61c246546a0"
    }
}
```

