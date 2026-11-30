**Example 1: 查询同资产同组件可合并修复的漏洞**



Input: 

```
tccli csip DescribeVulFixRecommendList --cli-unfold-argument  \
    --VulIds 10001 \
    --InstanceIds ins-a1b2c3d4 ins-e5f6g7h8 \
    --Offset 0 \
    --Limit 10
```

Output: 
```
{
    "Response": {
        "Data": [
            {
                "VulId": 10001,
                "VulName": "Discuz!X 安全漏洞",
                "CveId": "CVE-2024-12345",
                "IsCurrent": true,
                "AffectedHostCount": 2,
                "AffectedComponentCount": 2,
                "InstanceIds": [
                    "ins-a1b2c3d4",
                    "ins-e5f6g7h8"
                ],
                "Components": [
                    "openssl",
                    "zlib"
                ],
                "NeedReboot": false
            },
            {
                "VulId": 10002,
                "VulName": "OpenSSL 拒绝服务漏洞",
                "CveId": "CVE-2024-23456",
                "IsCurrent": false,
                "AffectedHostCount": 2,
                "AffectedComponentCount": 1,
                "InstanceIds": [
                    "ins-a1b2c3d4",
                    "ins-e5f6g7h8"
                ],
                "Components": [
                    "openssl"
                ],
                "NeedReboot": false
            }
        ],
        "TotalCount": 2,
        "RecommendCount": 1,
        "BaseComponents": [
            "openssl",
            "zlib"
        ],
        "AllVulIds": [
            10001,
            10002
        ],
        "Truncated": false,
        "RequestId": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
    }
}
```

