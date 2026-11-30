**Example 1: 1**



Input: 

```
tccli csip DescribeCWPMachineDatabases --cli-unfold-argument  \
    --MemberId mem-a01 \
    --Filter.Limit 1 \
    --InstanceId ins-4ty8h8gy
```

Output: 
```
{
    "Response": {
        "Databases": [
            {
                "BindIp": "::",
                "ConfigPath": "/etc/my.cnf",
                "DataPath": "/var/lib/mysql",
                "DatabaseId": "102002",
                "FirstTime": 1780470099,
                "GroupName": "",
                "IsNew": 0,
                "LogPath": "/var/lib/mysql/VM-16-4-centos.log",
                "MachineInfo": {
                    "AppId": 260199982,
                    "InstanceId": "ins-4ty8h8gy",
                    "InstanceName": "change_centos_tat_no_agent",
                    "OsInfo": "CentOS 7.8 64位",
                    "PrivateIP": "172.16.16.4",
                    "Quuid": "62740df1-aaaf-4787-a0aa-d3ddd72c635a",
                    "WanIp": ""
                },
                "Name": "MySQL",
                "Port": "3306",
                "Proto": "tcp",
                "UpdateTime": 1780902824,
                "User": "mysql",
                "Version": "5.7.44"
            }
        ],
        "Total": 1,
        "RequestId": "c8ca4b5f-8e32-4d41-9b8f-fccde8e03ea7"
    }
}
```

