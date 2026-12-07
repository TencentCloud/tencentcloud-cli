**Example 1: 创建一个双向同步任务**

创建一个双向同步任务，返回正向、反向两条链路的任务id

Input: 

```
tccli dts CreateSyncJob --cli-unfold-argument  \
    --Count 2 \
    --TimeSpan 1 \
    --PayMode PrePay \
    --SrcDatabaseType mysql \
    --SrcRegion ap-guangzhou \
    --DstDatabaseType cynosdbmysql \
    --DstRegion ap-guangzhou \
    --InstanceClass medium \
    --SyncTopology twoWay
```

Output: 
```
{
    "Response": {
        "JobIds": [
            "sync-eivc87yk",
            "sync-m2p9xqb3"
        ],
        "RequestId": "03a378be-372a-478b-beb7-19e4dd5027e2"
    }
}
```

**Example 2: 创建一个同步任务**

创建一个同步任务

Input: 

```
tccli dts CreateSyncJob --cli-unfold-argument  \
    --Count 1 \
    --TimeSpan 1 \
    --Specification Standard \
    --PayMode PrePay \
    --DstDatabaseType mysql \
    --DstRegion ap-guangzhou \
    --SrcDatabaseType mysql \
    --SrcRegion ap-guangzhou \
    --ExistedJobId sync-xascasas
```

Output: 
```
{
    "Response": {
        "JobIds": [
            "sync-eivc87yk"
        ],
        "RequestId": "03a378be-372a-478b-beb7-19e4dd5027e2"
    }
}
```

