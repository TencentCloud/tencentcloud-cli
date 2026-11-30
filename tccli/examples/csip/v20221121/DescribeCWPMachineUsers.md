**Example 1: 1**



Input: 

```
tccli csip DescribeCWPMachineUsers --cli-unfold-argument  \
    --MemberId mem-a01 \
    --Filter.Limit 1 \
    --InstanceId ins-4ty8h8gy
```

Output: 
```
{
    "Response": {
        "Total": 29,
        "Users": [
            {
                "FirstTime": 1780470099,
                "Gid": "53",
                "HomePath": "/usr/share/tomcat",
                "IsDomain": 999,
                "IsNew": 0,
                "IsRoot": 0,
                "IsSshLogin": 0,
                "IsSudo": 0,
                "LastLoginTime": 0,
                "LoginType": "0",
                "MachineInfo": {
                    "AppId": 260199982,
                    "InstanceId": "ins-4ty8h8gy",
                    "InstanceName": "change_centos_tat_no_agent",
                    "OsInfo": "CentOS 7.8 64位",
                    "PrivateIP": "172.16.16.4",
                    "Quuid": "62740df1-aaaf-4787-a0aa-d3ddd72c635a",
                    "WanIp": ""
                },
                "Name": "tomcat",
                "PasswordChangeTime": "2026-06-03",
                "PasswordDueTime": "永不过期",
                "PasswordLockDays": -1,
                "PasswordStatus": 1,
                "Shell": "/sbin/nologin",
                "ShellLoginStatus": 0,
                "Status": "0",
                "Uid": "53",
                "UpdateTime": 1780902824,
                "UserType": 999
            }
        ],
        "RequestId": "fdd9fca1-ff72-4a1b-aa4e-7344fa05956a"
    }
}
```

