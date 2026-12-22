**Example 1: 修改**



Input: 

```
tccli csip ModifyAgentRunModePolicy --cli-unfold-argument  \
    --CustomPolicy.Cpu 30 \
    --CustomPolicy.Memory 0 \
    --CustomPolicy.NetworkPps 100000 \
    --DelAdvanceModeInstanceIDs ins-ph00001405
```

Output: 
```
{
    "Response": {
        "RequestId": "ed84663f-8dc1-4b9e-a65f-8ab19490454e"
    }
}
```

