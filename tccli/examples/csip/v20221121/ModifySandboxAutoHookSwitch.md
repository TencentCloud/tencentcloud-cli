**Example 1: 对指定主机开启流量沙箱自动hook**



Input: 

```
tccli csip ModifySandboxAutoHookSwitch --cli-unfold-argument  \
    --InstanceIDs ins-a1*****4 \
    --Enable True \
    --MemberId mem-tencent-54*************0
```

Output: 
```
{
    "Response": {
        "RequestId": "a1b2c3d4-e5f6-7890-abcd-ef1234567890"
    }
}
```

