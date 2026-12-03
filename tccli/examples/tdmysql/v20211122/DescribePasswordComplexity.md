**Example 1: 实例开启密码复杂度**



Input: 

```
tccli tdmysql DescribePasswordComplexity --cli-unfold-argument  \
    --InstanceId tdsql3-lxnnxf7nmhrx
```

Output: 
```
{
    "Response": {
        "Enable": true,
        "InstanceId": "tdsql3-lxnnxf7nmhrx",
        "Length": 20,
        "MixedCaseCount": 2,
        "NumberCount": 2,
        "SpecialCharCount": 2,
        "RequestId": "663e6b96-df42-4e4c-bea5-af20be21ee5c"
    }
}
```

**Example 2: 实例关闭密码复杂度**



Input: 

```
tccli tdmysql DescribePasswordComplexity --cli-unfold-argument  \
    --InstanceId tdsql3-lxnnxf7nmhrx
```

Output: 
```
{
    "Response": {
        "Enable": false,
        "InstanceId": "tdsql3-lxnnxf7nmhrx",
        "RequestId": "7377b125-5db0-43fd-8e0e-f9e111b10860"
    }
}
```

