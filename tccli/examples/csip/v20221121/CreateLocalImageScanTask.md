**Example 1: 创建本地镜像扫描任务**



Input: 

```
tccli csip CreateLocalImageScanTask --cli-unfold-argument  \
    --MemberId mem-tencent-6f5795752f66e429 \
    --Name 20261201_151237 \
    --ScanType VUL \
    --Target.ExcludeImages 1089470 \
    --Target.Mode ALL \
    --Timeout 18000
```

Output: 
```
{
    "Response": {
        "RequestId": "72509666-bb55-43e8-8649-3e93dac60ea1"
    }
}
```

