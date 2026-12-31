**Example 1: 创建本地镜像敏感文件白名单**



Input: 

```
tccli csip CreateLocalImageSensitiveFileWhitelist --cli-unfold-argument  \
    --MemberId mem-tencent-54213b157ddf7170 \
    --Remark 镜像详情-敏感文件-批量加白 \
    --Scope 1 \
    --SecretFileAggIds b767554048017345e032aa0d94f93dc3 \
    --Status 0
```

Output: 
```
{
    "Response": {
        "RequestId": "d92bc0aa-23eb-4de4-856f-31afc820a1b3"
    }
}
```

