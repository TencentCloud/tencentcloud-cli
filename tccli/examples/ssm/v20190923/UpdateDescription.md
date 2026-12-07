**Example 1: 更新凭据描述信息**

更新当前账号下指定凭据的描述信息。

Input: 

```
tccli ssm UpdateDescription --cli-unfold-argument  \
    --SecretName lzctests \
    --Description 'new desc'
```

Output: 
```
{
    "Response": {
        "RequestId": "dfa4908b-a586-4d44-8f76-3fad156c1be2",
        "SecretName": "lzctests"
    }
}
```

