**Example 1: 1**



Input: 

```
tccli csip DescribeCWPMachineInitServices --cli-unfold-argument  \
    --MemberId mem-a01 \
    --Filter.Limit 1 \
    --InstanceId ins-4ty8h8gy
```

Output: 
```
{
    "Response": {
        "InitServices": [
            {
                "FirstTime": 1779677920,
                "IsAutoRun": 1,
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
                "Name": "network",
                "Path": "",
                "Status": "1",
                "Type": "unknow",
                "UpdateTime": 1780902825,
                "User": ""
            }
        ],
        "Total": 2,
        "RequestId": "7c68a033-4368-4b02-afd4-e65856a44558"
    }
}
```

