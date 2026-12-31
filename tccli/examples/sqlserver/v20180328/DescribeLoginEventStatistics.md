**Example 1: 查询账号登录事件统计**

按账号过滤 + 时间窗 + 分页排序，返回整体概览与账号维度聚合。

Input: 

```
tccli sqlserver DescribeLoginEventStatistics --cli-unfold-argument  \
    --InstanceId mssql-j8kv137v \
    --LoginName Super \
    --StartTime 2026-10-07 00:00:00 \
    --EndTime 2026-10-14 23:59:59 \
    --PageIndex 1 \
    --PageSize 20 \
    --SortColumn LoginName \
    --SortDirection asc
```

Output: 
```
{
    "Response": {
        "InstanceId": "mssql-j8kv137v",
        "TotalCount": 1,
        "OverallEventSet": [
            {
                "LoginName": "ALL",
                "LoginFailedCount": 0,
                "LoginSuccessCount": 48,
                "LoginCount": 48,
                "LogoutCount": 38,
                "LoginFailedPercentage": 0.0,
                "LoginSuccessPercentage": 100.0,
                "DistinctIpCount": 14,
                "DistinctHostCount": 0
            }
        ],
        "PerLoginEventSet": [
            {
                "LoginName": "Super",
                "LoginFailedCount": 0,
                "LoginSuccessCount": 24,
                "LoginCount": 24,
                "LogoutCount": 19,
                "DistinctIpCount": 9,
                "DistinctHostCount": 0,
                "LoginFailedPercentage": 0.0,
                "LoginSuccessPercentage": 100.0,
                "LastLoginSuccessTimeUtc": "2026-10-09 06:30:17.303",
                "LastLoginSuccessTimeLocal": "2026-10-09 14:30:17.303"
            }
        ],
        "RequestId": "5729760c-db94-4c71-a1ee-ebd43adae189"
    }
}
```

