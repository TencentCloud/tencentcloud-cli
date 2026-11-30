**Example 1: 1**



Input: 

```
tccli csip DescribeCWPMachineEnvs --cli-unfold-argument  \
    --MemberId mem-a01 \
    --Filter.Limit 1 \
    --InstanceId ins-4ty8h8gy
```

Output: 
```
{
    "Response": {
        "Envs": [
            {
                "FirstTime": 1780470098,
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
                "Name": "JAVA_HOME",
                "Type": "0",
                "UpdateTime": 1780902825,
                "User": "root",
                "Value": "/usr/lib/jvm/java-1.8.0-openjdk-1.8.0.412.b08-1.el7_9.x86_64"
            }
        ],
        "Total": 43,
        "RequestId": "9226415d-b570-4b57-a283-fff16fd73f21"
    }
}
```

