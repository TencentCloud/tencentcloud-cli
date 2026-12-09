**Example 1: 查询云应用实例 License 信息**



Input: 

```
tccli cloudapp DescribeCloudappLicense --cli-unfold-argument  \
    --CloudappId cloudapp-260128-3
```

Output: 
```
{
    "Response": {
        "AdditionLicenseList": [
            {
                "AuthorizedCloudappId": "cloudapp-260128-3",
                "AuthorizedCloudappRoleId": "",
                "AuthorizedSpecification": [
                    {
                        "ParamKey": "Version",
                        "ParamKeyName": "版本",
                        "ParamValue": "standard",
                        "ParamValueName": "有赞商城普通版"
                    }
                ],
                "AuthorizedUserUin": "700002335211",
                "BillingMode": 1,
                "CreateSource": "ordersn:11:1",
                "IssueDate": "2026-01-28T10:52:36+08:00",
                "LicenseData": {
                    "Metadata": []
                },
                "LicenseId": "700002335211:pkg-aoxtyxg99:cloudapp-260128-3:c88131012",
                "LicenseLevel": "Child",
                "LicenseMode": "Permanent",
                "LicenseStatus": "Issued",
                "LicenseType": "Standard",
                "LifeSpan": -1,
                "LifeSpanUnit": "",
                "ProviderId": 100000070,
                "ProviderUin": "700002335211",
                "SoftwarePackageId": "pkg-aoxtyxg99",
                "SoftwarePackageVersion": "0.0.1"
            }
        ],
        "DosageItems": [
            {
                "Status": "Issued"
            }
        ],
        "MainLicense": {
            "AuthorizedCloudappId": "cloudapp-260128-3",
            "AuthorizedCloudappRoleId": "",
            "AuthorizedSpecification": [
                {
                    "ParamKey": "Version",
                    "ParamKeyName": "版本",
                    "ParamValue": "standard",
                    "ParamValueName": "有赞商城普通版"
                }
            ],
            "AuthorizedUserUin": "700002335211",
            "BillingMode": 1,
            "CreateSource": "ordersn:11:1",
            "IssueDate": "2026-01-28T10:47:23+08:00",
            "LicenseData": {
                "Metadata": []
            },
            "LicenseId": "700002335211:pkg-aoxtyxg99:cloudapp-260128-3:m44603561",
            "LicenseLevel": "Master",
            "LicenseMode": "Permanent",
            "LicenseStatus": "WaitIssue",
            "LicenseType": "Standard",
            "LifeSpan": -1,
            "LifeSpanUnit": "",
            "ProviderId": 100000070,
            "ProviderUin": "700002335211",
            "SoftwarePackageId": "pkg-aoxtyxg99",
            "SoftwarePackageVersion": "0.0.1"
        },
        "RequestId": "a0749d10-06c7-4ea4-8906-795e31bce66a"
    }
}
```

