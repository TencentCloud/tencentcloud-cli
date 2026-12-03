**Example 1: 1**



Input: 

```
tccli csip DescribeCWPSummary --cli-unfold-argument  \
    --MemberId mem-fsanog
```

Output: 
```
{
    "Response": {
        "CloudMachineInfo": [
            {
                "CloudFromEnum": "AWS",
                "Count": 1
            }
        ],
        "ExposedMachineCount": 0,
        "NewMachineCount": 8,
        "NotProtectedCount": 7,
        "OfflineAgentCount": 4,
        "UnauthorizedAgentCount": 4,
        "UninstalledAgentCount": 0,
        "RequestId": "c3785be5-a286-4015-83e2-4b46582e3f01"
    }
}
```

