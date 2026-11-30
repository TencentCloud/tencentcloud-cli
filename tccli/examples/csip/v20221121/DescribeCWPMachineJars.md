**Example 1: 1**



Input: 

```
tccli csip DescribeCWPMachineJars --cli-unfold-argument  \
    --MemberId mem-casd2r \
    --Filter.Limit 1 \
    --InstanceId ins-4ty8h8gy
```

Output: 
```
{
    "Response": {
        "Jars": [
            {
                "FirstTime": 1780881134,
                "Id": "1018500",
                "IsNew": 1,
                "MachineInfo": {
                    "AppId": 260199982,
                    "InstanceId": "ins-4ty8h8gy",
                    "InstanceName": "change_centos_tat_no_agent",
                    "OsInfo": "CentOS 7.8 64位",
                    "PrivateIP": "172.16.16.4",
                    "Quuid": "62740df1-aaaf-4787-a0aa-d3ddd72c635a",
                    "WanIp": ""
                },
                "Name": "tomcat-juli.jar",
                "Path": "/usr/share/tomcat/lib/tomcat-juli.jar",
                "Status": "0",
                "Type": "3",
                "UpdateTime": 1780899225,
                "Version": ""
            }
        ],
        "Total": 45,
        "RequestId": "e71840dc-c1c7-49be-a646-0b4be1acfad8"
    }
}
```

