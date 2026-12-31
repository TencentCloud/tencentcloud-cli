**Example 1: 修改规则优先级配置**



Input: 

```
tccli fwm ModifyAclPriorityConfig --cli-unfold-argument  \
    --Mode manual
```

Output: 
```
{
    "Response": {
        "RequestId": "3b3a1d2e-4f5c-6789-abcd-ef0123456789",
        "Mode": "manual",
        "RenumberError": ""
    }
}
```

