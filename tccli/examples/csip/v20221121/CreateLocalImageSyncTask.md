**Example 1: 创建本地镜像同步任务**



Input: 

```
tccli csip CreateLocalImageSyncTask --cli-unfold-argument  \
    --ClusterCaMd5 6c3967fcdabc3697ca38dec1c24bfc07 \
    --MemberId mem-tencent-54213b157ddf7170 \
    --SyncMode CLUSTER
```

Output: 
```
{
    "Response": {
        "RequestId": "ff761a10-98e7-4c41-a6df-74acb6e5ecf4"
    }
}
```

