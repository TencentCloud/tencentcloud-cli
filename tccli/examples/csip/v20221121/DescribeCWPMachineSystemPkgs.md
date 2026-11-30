**Example 1: 1**



Input: 

```
tccli csip DescribeCWPMachineSystemPkgs --cli-unfold-argument  \
    --MemberId mem-a01 \
    --Filter.Limit 1 \
    --InstanceId ins-4ty8h8gy
```

Output: 
```
{
    "Response": {
        "SystemPkgs": [
            {
                "Desc": "The ROOT and examples web applications for Apache Tomcat",
                "FirstTime": 1780470098,
                "InstallTime": 1780466989,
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
                "Name": "tomcat-webapps",
                "Type": "rpm",
                "UpdateTime": 1780902824,
                "Version": "7.0.76"
            }
        ],
        "Total": 627,
        "RequestId": "ee636af8-0ea0-4fda-b36a-9f92331ca93d"
    }
}
```

