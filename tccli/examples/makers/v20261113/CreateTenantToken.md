**Example 1: 签发子 API Token**



Input: 

```
tccli makers CreateTenantToken --cli-unfold-argument  \
    --ZoneId zone-************ \
    --Name capi-doc-1130 \
    --TenantId capi-doc-1130 \
    --Expired 3600
```

Output: 
```
{
    "Response": {
        "AppId": 1300000000,
        "SubAccountUin": "700*********",
        "TokenData": {
            "Active": null,
            "CreatedOn": "2026-11-30T07:48:39.263Z",
            "Expired": 1796028519,
            "Name": "capi-doc-1130",
            "Token": "CfD*************************************************************",
            "TokenId": "tenant-************",
            "Type": "tenant"
        },
        "Uin": "700*********",
        "RequestId": "a1c95307-162f-4f3e-8e74-60cc94a93fbf"
    }
}
```

