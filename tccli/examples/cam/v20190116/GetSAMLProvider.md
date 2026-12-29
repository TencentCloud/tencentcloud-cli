**Example 1: 查询身份提供商详情**

查询身份提供商详情

Input: 

```
tccli cam GetSAMLProvider --cli-unfold-argument  \
    --Name role_saml
```

Output: 
```
{
    "Response": {
        "Certificates": [
            {
                "Fingerprint": "13ECCA4******************100982CBB5",
                "NotAfter": "2035-07-24 00:19:36",
                "NotBefore": "2025-07-24 00:18:36"
            }
        ],
        "CreateTime": "2022-11-30 15:44:02",
        "Description": "",
        "ModifyTime": "2022-11-30 15:44:02",
        "Name": "role_saml",
        "SAMLMetadata": "PD94bWwgdmVyc2lvbj0c***********************tZDpFbnRpdHlEZXNjcmlwdG9yPg==",
        "RequestId": "cdf922ff-006f-4420-9ef3-d0f553c1feb1"
    }
}
```

