**Example 1: 查询本地镜像最后同步时间**



Input: 

```
tccli csip DescribeLocalImageLastSyncTime --cli-unfold-argument  \
    --MemberId mem-tencent-6f5795752f66e429
```

Output: 
```
{
    "Response": {
        "IsSyncing": true,
        "LastSyncTime": "2026-12-07T18:19:35+08:00",
        "RequestId": "5fdfbdde-8034-43a2-b18f-1dec47735c5a"
    }
}
```

