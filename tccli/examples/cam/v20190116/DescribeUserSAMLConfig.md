**Example 1: 查询用户SAML配置**

查询用户SAML配置

Input: 

```
tccli cam DescribeUserSAMLConfig --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "AuxiliaryDomain": "",
        "Certificates": [
            {
                "Fingerprint": "13ECCA4***************************************************82CBB5",
                "NotAfter": "2035-07-24 00:19:36",
                "NotBefore": "2025-07-24 00:18:36"
            }
        ],
        "SAMLMetadata": "PD94bWwgdmVyc2lvbj0iMS4wIiB**************************DpFbnRpdHlEZXNjcmlwdG9yPg==",
        "Status": 11,
        "RequestId": "657d9834-cc55-4088-a8a0-e2e702ba6b05"
    }
}
```

