**Example 1: 创建容器镜像敏感文件白名单**



Input: 

```
tccli csip CreateImageSensitiveFileWhitelist --cli-unfold-argument  \
    --SecretFileAggIds b353bf6150c9f1298e1722c9df3001c3 \
    --Scope 1
```

Output: 
```
{
    "Response": {
        "RequestId": "062555a3-21e8-44cf-a1c7-8b05510b0f49"
    }
}
```

