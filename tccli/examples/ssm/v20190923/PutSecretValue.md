**Example 1: 增加新版本凭据**

为当前账号下的自定义凭据新增一个文本类型的凭据版本。

Input: 

```
tccli ssm PutSecretValue --cli-unfold-argument  \
    --SecretName lzctest \
    --VersionId v2.0 \
    --SecretString <SecretString>
```

Output: 
```
{
    "Response": {
        "RequestId": "6764f1f5-8229-4033-a831-46180aee30cf",
        "SecretName": "lzctest",
        "VersionId": "v2.0"
    }
}
```

