**Example 1: 查询密码破解配置**

查询密码破解配置

Input: 

```
tccli csip DescribeBruteAttackConfigEDR --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "BanBlackIp": 1,
        "BanByRule": 1,
        "BanTtl": 4500,
        "BanVulIp": 1,
        "CustomExcludeQuuids": [],
        "CustomQuuids": [],
        "CustomScope": 1,
        "CustomTagIds": [],
        "IsDefault": false,
        "ModifyTime": "2026-09-20T10:51:48+08:00",
        "OpenSmartMode": 1,
        "Rules": [
            {
                "LoginFailTimes": 10,
                "TimeRange": 10
            }
        ],
        "SystemExcludeQuuids": [],
        "SystemQuuids": [],
        "SystemScope": 1,
        "SystemTagIds": [],
        "RequestId": "a9f61032-7220-4f7f-9215-3e460fa21892"
    }
}
```

