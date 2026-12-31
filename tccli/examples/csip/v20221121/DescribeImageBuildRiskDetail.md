**Example 1: DescribeImageBuildRiskDetail**



Input: 

```
tccli csip DescribeImageBuildRiskDetail --cli-unfold-argument  \
    --MemberId mem-12e1se11 \
    --Id 1055
```

Output: 
```
{
    "Response": {
        "Detail": {
            "AffectedCICDImageCount": 0,
            "AffectedRegistryImageCount": 1,
            "Description": "应用程序代码中不应硬编码密码或密钥。将密码、API 密钥或其他敏感凭证直接写入代码会带来严重安全风险：代码上传到版本控制系统后，攻击者可获取敏感信息访问数据库或第三方服务。硬编码的凭证难以轮换，也增加运维复杂度。正确做法是使用密钥管理服务存储敏感信息，通过文件挂载或运行时注入提供给应用程序。",
            "FirstFoundTime": "2026-10-17T03:38:04+08:00",
            "FixSuggestion": "将密码和密钥移至密钥管理服务（如 Vault、云 KMS）或通过 Kubernetes Secrets 以文件方式挂载，避免硬编码在代码或环境变量中。",
            "Id": 1055,
            "ImageId": 1512,
            "ImageName": "43.***.**.***/******/***-test-***:***",
            "ImageTag": "v07",
            "Instruction": "RUN /bin/sh -c echo \"$AK\"=************************************ * ********",
            "LatestFoundTime": "2026-10-19T03:44:03+08:00",
            "LayerId": "sha256:4f4fb700ef54461cfa02571ae0db9a0dc1e0cdb5577484a6d75e68dc38e8acc1",
            "LayerIndex": 4,
            "Level": "HIGH",
            "RuleId": 1,
            "RuleName": "代码应避免硬编码密码和密钥"
        },
        "RequestId": "a7a9b8c2-ba5b-4233-80c7-e9c00665b80a"
    }
}
```

