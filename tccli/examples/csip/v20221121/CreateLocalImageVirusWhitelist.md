**Example 1: 创建本地镜像木马白名单**



Input: 

```
tccli csip CreateLocalImageVirusWhitelist --cli-unfold-argument  \
    --Name specimen_d6465b338d68af74d759dff13ef0d671 \
    --Remark 全部镜像新增镜像 \
    --Scope 1 \
    --Status 1 \
    --VirusId 990233 \
    --Md5List d*********00b204e9800********272
```

Output: 
```
{
    "Response": {
        "RequestId": "c917d32c-19f1-4e79-9b00-3230e0024756"
    }
}
```

