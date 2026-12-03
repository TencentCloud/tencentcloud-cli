**Example 1: 获取硬件设备信息**



Input: 

```
tccli mna GetHardwareInfo --cli-unfold-argument  \
    --Vendor JACKY \
    --SN mnatest1203
```

Output: 
```
{
    "Response": {
        "LicensePayMode": 0,
        "Payer": 0,
        "SN": "mnatest1203",
        "Vendor": "JACKY",
        "RequestId": "d4c1d852-abcf-4898-9f93-3b7fc6d2a2b5"
    }
}
```

