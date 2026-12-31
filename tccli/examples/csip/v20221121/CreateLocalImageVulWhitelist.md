**Example 1: 创建本地镜像漏洞白名单**



Input: 

```
tccli csip CreateLocalImageVulWhitelist --cli-unfold-argument  \
    --PocId TVD-2022-5035 \
    --Remark 全部镜像-新增验证 \
    --Scope 1 \
    --Status 1
```

Output: 
```
{
    "Response": {
        "RequestId": "15b0cc29-9573-4726-b210-bb28c03f47ae"
    }
}
```

