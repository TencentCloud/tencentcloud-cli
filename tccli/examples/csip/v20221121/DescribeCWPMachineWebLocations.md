**Example 1: 1**



Input: 

```
tccli csip DescribeCWPMachineWebLocations --cli-unfold-argument  \
    --MemberId mem-a01 \
    --InstanceId ins-4ty8h8gy
```

Output: 
```
{
    "Response": {
        "Total": 1,
        "WebLocations": [
            {
                "Command": "",
                "FirstTime": 1780470098,
                "Ip": "",
                "IsNew": 0,
                "MachineInfo": {
                    "AppId": 260199982,
                    "InstanceId": "ins-4ty8h8gy",
                    "InstanceName": "change_centos_tat_no_agent",
                    "OsInfo": "CentOS 7.8 64位",
                    "PrivateIP": "172.16.16.4",
                    "Quuid": "62740df1-aaaf-4787-a0aa-d3ddd72c635a",
                    "WanIp": ""
                },
                "MainPath": "/usr/share/tomcat/webapps/ROOT",
                "MainPathOwner": "tomcat",
                "Name": "localhost",
                "PathCount": 5,
                "Permission": "drwxr-xr-x",
                "Port": "8080",
                "Proto": "http",
                "SafeStatus": 0,
                "ServiceType": "Tomcat",
                "UpdateTime": 1780902825,
                "User": "tomcat",
                "WebId": "c27258b9602bf5e5250be4f3cd850dc8"
            }
        ],
        "RequestId": "eb7d0c13-7c05-4bd3-bd8b-5c74d3e3b886"
    }
}
```

