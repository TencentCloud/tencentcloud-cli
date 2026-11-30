**Example 1: 1**



Input: 

```
tccli csip DescribeCWPMachineWebServices --cli-unfold-argument  \
    --MemberId mem-a01 \
    --InstanceId ins-4ty8h8gy
```

Output: 
```
{
    "Response": {
        "Total": 1,
        "WebServices": [
            {
                "BinPath": "/usr/lib/jvm/java-1.8.0-openjdk-1.8.0.412.b08-1.el7_9.x86_64/jre/bin/java",
                "ConfigPath": "/usr/share/tomcat/conf/server.xml",
                "FirstTime": 1780470098,
                "Id": "131012",
                "InstallPath": "/usr/share/tomcat",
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
                "Name": "Tomcat",
                "ProcessCount": 1,
                "UpdateTime": 1780902825,
                "User": "tomcat",
                "Version": "7.0.76"
            }
        ],
        "RequestId": "716e5d9e-c19b-4a85-ac4a-6a475894d832"
    }
}
```

