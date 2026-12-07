**Example 1: 查询域名清除缓存任务信息**



Input: 

```
tccli tcb DescribePlatformHTTPServiceCachePurgeTask --cli-unfold-argument  \
    --PlatformId pf-**********6m3 \
    --Domain *.***********************.cn \
    --CacheType EO \
    --TaskId *******q3cim \
    --PurgeType PURGE_URL \
    --StartTime 2026-12-02T06:24:57Z \
    --EndTime 2026-12-02T06:24:57Z \
    --Offset 0 \
    --Limit 100
```

Output: 
```
{
    "Response": {
        "Tasks": [
            {
                "CacheType": "EO",
                "CreateTime": "2026-12-02T06:24:57Z",
                "Method": "DELETE",
                "PurgeType": "PURGE_URL",
                "Status": "SUCCESS",
                "Targets": [
                    "https://a.**********************u.cn/cloudbaseenv.json"
                ],
                "TaskId": "*******q3cim",
                "UpdateTime": "2026-12-02T06:25:12Z"
            }
        ],
        "TotalCount": 1,
        "RequestId": "36519024-5cfa-471d-8318-181941b21503"
    }
}
```

