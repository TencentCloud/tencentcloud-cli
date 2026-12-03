**Example 1: 示例1**



Input: 

```
tccli mna GetGroupDetail --cli-unfold-argument  \
    --GroupId cliGrp-16kopo5q9o \
    --PageSize 10 \
    --PageNumber 1
```

Output: 
```
{
    "Response": {
        "DeviceInfos": [
            {
                "AccessClustersSource": "Device",
                "AccessScope": 0,
                "AllowedClusterIds": [
                    "cluster-cqdor7tm2d"
                ],
                "AllowedRegions": [],
                "CreateTime": "1778583375000",
                "DeviceId": "mna-5l867k3wb0",
                "DeviceName": "test-anqi",
                "FlowTrunc": 0,
                "GroupId": "",
                "GroupName": "",
                "LastTime": "0",
                "LicensePayMode": 0,
                "Payer": 0,
                "Remark": "",
                "Sn": "",
                "Vendor": ""
            }
        ],
        "GroupInfo": {
            "AccessClustersConfigured": 0,
            "AllowedClusterIds": [],
            "CreateTime": "1795330744000",
            "Description": "salmondlu-test-des",
            "DeviceNum": 3,
            "GroupId": "cliGrp-16kopo5q9o",
            "GroupName": "salmondlu-test",
            "UpdateTime": "1795422072000"
        },
        "Length": 3,
        "TotalPage": 1,
        "RequestId": "2a13130c-bad5-4f06-b0a4-36e53aee4ddc"
    }
}
```

