**Example 1: 轮转云产品凭据**

对指定的云产品凭据发起轮转，并返回异步任务 ID。

Input: 

```
tccli ssm RotateProductSecret --cli-unfold-argument  \
    --SecretName test3-db-secret
```

Output: 
```
{
    "Response": {
        "RequestId": "2609a8fd-4584-4f89-98be-8c7ae1b81ef4",
        "FlowID": 43416
    }
}
```

