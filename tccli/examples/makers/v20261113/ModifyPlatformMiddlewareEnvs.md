**Example 1: 保存环境变量**

示例报文，非线上测试结果。

Input: 

```
tccli makers ModifyPlatformMiddlewareEnvs --cli-unfold-argument  \
    --ZoneId zone-example \
    --Envs.0.Key APP_MODE \
    --Envs.0.Value prod \
    --Envs.0.IsSecret False
```

Output: 
```
{
    "Response": {
        "RequestId": "00000000-0000-4000-8000-000000000008"
    }
}
```

