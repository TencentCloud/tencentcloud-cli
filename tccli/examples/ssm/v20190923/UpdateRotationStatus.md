**Example 1: 设置云产品凭据轮转策略**

开启指定凭据的自动轮转并设置轮转周期。

Input: 

```
tccli ssm UpdateRotationStatus --cli-unfold-argument  \
    --SecretName lzctests \
    --EnableRotation true \
    --Frequency 35 \
    --RotationBeginTime '2099-01-02 15:04:05'
```

Output: 
```
{
    "Response": {
        "RequestId": "2609a8fd-4584-4f89-98be-8c7ae1b81ef4"
    }
}
```

