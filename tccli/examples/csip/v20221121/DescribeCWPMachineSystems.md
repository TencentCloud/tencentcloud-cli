**Example 1: 1**



Input: 

```
tccli csip DescribeCWPMachineSystems --cli-unfold-argument  \
    --MemberId mem-a01 \
    --InstanceId ins-4ty8h8gy
```

Output: 
```
{
    "Response": {
        "Systems": [
            {
                "Cpu": "AMD EPYC 9K65 192-Core Processor",
                "CpuLoad": "0.04",
                "CpuLoadNum": "0.0200",
                "CpuSize": 2,
                "DiskLoad": "15.25",
                "DiskSize": 50267,
                "FirstTime": 1779677921,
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
                "MemLoad": "30.87",
                "MemSize": 1966,
                "PartitionCount": 1,
                "UpdateTime": 1780902824
            }
        ],
        "Total": 1,
        "RequestId": "4bb18d47-f4b8-4a1c-b646-df8edb98cd21"
    }
}
```

