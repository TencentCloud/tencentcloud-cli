**Example 1: 示例1 批量隔离实例**

<p>按实例逐个返回结果；实例不存在、状态不是 running 或数据库更新报错时进入 FailedInstanceIds</p>

Input: 

```
tccli nexa IsolateInstances --cli-unfold-argument  \
    --InstanceIds tdsqlnexa-fce56bbe tdsqlnexa-sewqwefg
```

Output: 
```
{
    "Response": {
        "SuccessInstanceIds": [
            "tdsqlnexa-fce56bbe"
        ],
        "FailedInstanceIds": [
            "tdsqlnexa-sewqwefg"
        ],
        "RequestId": "ad6ca5b0-1619-4e31-aac1-bca8f026dbe4"
    }
}
```

