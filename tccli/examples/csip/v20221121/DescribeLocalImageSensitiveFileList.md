**Example 1: 查询本地镜像敏感文件列表**



Input: 

```
tccli csip DescribeLocalImageSensitiveFileList --cli-unfold-argument  \
    --Filter.Filters.0.Name ImageId \
    --Filter.Filters.0.OperatorType 7 \
    --Filter.Filters.0.Values 1091919 \
    --Filter.Limit 20 \
    --Filter.Offset 0 \
    --MemberId mem-tencent-1eea1069187aa5a6
```

Output: 
```
{
    "Response": {
        "SensitiveFileList": [
            {
                "AffectedLocalImageCount": 2,
                "Category": [
                    "密钥"
                ],
                "FileMd5": "987973e50178aa79858c0d1bf576814f",
                "FileName": "azure-storage-account-key.txt",
                "FilePath": "/samples/by-rule/azure-storage-account-key.txt",
                "FirstFoundTime": "2026-12-02T19:53:26+08:00",
                "Id": 81,
                "LatestFoundTime": "2026-12-02T19:53:26+08:00",
                "Level": "CRITICAL",
                "SecretFileAggId": "21e47d0286542732bef1f41159b61f92"
            }
        ],
        "TotalCount": 7,
        "RequestId": "d09327f0-429f-4521-a362-dd39287cea16"
    }
}
```

