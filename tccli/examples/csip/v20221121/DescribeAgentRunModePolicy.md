**Example 1: 查询**



Input: 

```
tccli csip DescribeAgentRunModePolicy --cli-unfold-argument  \
    --AdvanceLimit 1 \
    --BasicLimit 1 \
    --CustomLimit 1
```

Output: 
```
{
    "Response": {
        "AdvanceMachines": [
            {
                "Quuid": "b59c0a2b-6a3f-5e22-b7ef-1b38b9680580",
                "InstanceId": "ins-ph00005605",
                "InstanceName": "perfhost-20261017-005605",
                "PrivateIp": "10.0.21.229",
                "PublicIp": "119.91.136.178"
            }
        ],
        "AdvanceTotalCount": 312298,
        "BasicMachines": [
            {
                "Quuid": "b55d8b65-cf49-4233-962d-63fbc6deb1ed",
                "InstanceId": "ins-rz2cu91e",
                "InstanceName": "VM-16-8-tencentos",
                "PrivateIp": "172.16.16.8",
                "PublicIp": "119.91.136.178"
            }
        ],
        "BasicTotalCount": 34702,
        "CustomMachines": [
            {
                "Quuid": "00423f45-db7b-5083-9a08-600bf92d8dd8",
                "InstanceId": "ins-ph00348331",
                "InstanceName": "perfhost-20261017-348331",
                "PrivateIp": "10.5.80.171",
                "PublicIp": "119.91.136.178"
            }
        ],
        "CustomPolicy": {
            "Cpu": 30,
            "Memory": 0,
            "NetworkPps": 100000
        },
        "CustomTotalCount": 3000,
        "RequestId": "68711953-4b14-4e6b-b5f1-4f8a3de6fd88"
    }
}
```

