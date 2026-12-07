**Example 1: 清除域名下url缓存**



Input: 

```
tccli tcb PurgePlatformHTTPServiceCache --cli-unfold-argument  \
    --PlatformId pf-3a**c******** \
    --Domain *.rgw***e.*o*ao************* \
    --Targets https://a.*g********y*******i***u.cn/cloudbaseenv.json \
    --CacheType EO \
    --PurgeType PURGE_URL
```

Output: 
```
{
    "Response": {
        "CacheType": "EO",
        "TaskId": "*****d7q3cim",
        "RequestId": "8ac85a81-78d6-49e2-8a0e-a87836eb6928"
    }
}
```

