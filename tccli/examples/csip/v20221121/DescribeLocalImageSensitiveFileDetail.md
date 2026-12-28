**Example 1: 查询本地镜像敏感文件详情**



Input: 

```
tccli csip DescribeLocalImageSensitiveFileDetail --cli-unfold-argument  \
    --MemberId mem-tencent-54213b157ddf7170 \
    --SecretFileAggId 21e47d0286542732bef1f41159b61f92
```

Output: 
```
{
    "Response": {
        "Detail": {
            "AffectedLocalImageCount": 2,
            "Category": [
                "密钥"
            ],
            "FileMd5": "987973e50178aa79858c0d1bf576814f",
            "FileName": "azure-storage-account-key.txt",
            "FilePath": "/samples/by-rule/azure-storage-account-key.txt",
            "FirstFoundTime": "2026-11-30T17:38:45+08:00",
            "Id": 70,
            "LatestFoundTime": "2026-12-01T16:31:19+08:00",
            "Level": "CRITICAL",
            "MatchDetails": [
                {
                    "Category": "密钥",
                    "Description": "源分类: Azure",
                    "EndLine": 1,
                    "FixSuggestion": "移除硬编码密钥，改用环境变量或密钥管理服务注入，并立即吊销轮换该密钥",
                    "Level": "CRITICAL",
                    "MatchData": "ntName=demostorage;AccountKey=****************************************************************************************;EndpointSuffix=core",
                    "RuleId": "azure-storage-account-key",
                    "RuleName": "Azure Storage Account 密钥",
                    "StartLine": 1
                }
            ],
            "SecretFileAggId": "21e47d0286542732bef1f41159b61f92"
        },
        "RequestId": "07dc2aa1-9744-4a86-b560-778962ba69fc"
    }
}
```

