**Example 1: 示例1 批量解隔离实例**

<p>只有处于 isolated 状态的实例会被恢复为 running；不存在或状态不符的实例进入 FailedInstanceIds</p>

Input: 

```
tccli nexa ReleaseIsolatedInstances --cli-unfold-argument  \
    --InstanceIds tdsqlnexa-99918e45 tdsqlnexa-12345sda
```

Output: 
```
{
    "Response": {
        "SuccessInstanceIds": [
            "tdsqlnexa-99918e45"
        ],
        "FailedInstanceIds": [
            "tdsqlnexa-12345sda"
        ],
        "RequestId": "be59ab41-a25b-4045-ae70-ce6d2c3ea4be"
    }
}
```

