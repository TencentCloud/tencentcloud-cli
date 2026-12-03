**Example 1: 关闭密码复杂度**



Input: 

```
tccli tdmysql ModifyPasswordComplexity --cli-unfold-argument  \
    --InstanceId tdsql3-lxnnxf7nmhrx \
    --Enable False
```

Output: 
```
{
    "Response": {
        "FlowId": 80038,
        "RequestId": "8791ae28-b459-4649-83db-9f1c954eca5d"
    }
}
```

**Example 2: 开启密码复杂度**



Input: 

```
tccli tdmysql ModifyPasswordComplexity --cli-unfold-argument  \
    --InstanceId tdsql3-lxnnxf7nmhrx \
    --Enable True \
    --MixedCaseCount 2 \
    --NumberCount 2 \
    --SpecialCharCount 2 \
    --Length 20
```

Output: 
```
{
    "Response": {
        "FlowId": 80039,
        "RequestId": "1b6f5c82-58dc-4bee-97f3-b62d4a0d724d"
    }
}
```

