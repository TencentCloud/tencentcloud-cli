**Example 1: 修改本地镜像定时扫描任务配置**



Input: 

```
tccli csip ModifyLocalImageTimedScanTaskConfig --cli-unfold-argument  \
    --Enable False \
    --Id 992156 \
    --MemberId mem-tencent-54213b157ddf7170
```

Output: 
```
{
    "Response": {
        "RequestId": "1e4ffd9d-7db7-4fc7-be55-3368df0f326d"
    }
}
```

