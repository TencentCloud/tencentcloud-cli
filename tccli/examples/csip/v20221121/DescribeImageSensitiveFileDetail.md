**Example 1: 查询镜像敏感文件详情**



Input: 

```
tccli csip DescribeImageSensitiveFileDetail --cli-unfold-argument  \
    --SecretFileAggId 00261f80ca4558bc143c68c52fae7950
```

Output: 
```
{
    "Response": {
        "Detail": {
            "Category": [
                "令牌"
            ],
            "FileMd5": "1130ea1f84ef364c038f1de885655fd3",
            "FileName": "secret.cfg",
            "FilePath": "/secret_test/secret.cfg",
            "FirstFoundTime": "2026-10-12T10:58:15+08:00",
            "Id": 6,
            "LatestFoundTime": "2026-10-12T13:47:06+08:00",
            "LayerId": "sha256:22c*****************edfe78ff4ac0a24ec691bd0d20905458bc1ec059e9cb",
            "Level": "CRITICAL",
            "MatchDetails": [
                {
                    "Category": "密钥",
                    "Description": "源分类: AWS ******************",
                    "EndLine": 4,
                    "FixSuggestion": "移除硬编码密钥，改用环境变量或密钥管理服务注入，并立即吊销轮换该密钥",
                    "Level": "LOW",
                    "MatchData": "AWS_ACCESS_KEY_ID=******************** ",
                    "RuleId": "aws-access-key-id",
                    "RuleName": "AWS 访问密钥 ID",
                    "StartLine": 4
                }
            ],
            "SecretFileAggId": "00261f80ca4558bc143c68c52fae7950"
        },
        "RequestId": "1e20ce3d-b9cd-4d17-838d-2a75b82f88e2"
    }
}
```

