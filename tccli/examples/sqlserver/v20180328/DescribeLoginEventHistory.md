**Example 1: 查询账号登录事件历史明细**

按账号 + 事件类型 + 时间窗 + 分页排序，返回明细列表与总行数。

Input: 

```
tccli sqlserver DescribeLoginEventHistory --cli-unfold-argument  \
    --InstanceId mssql-j8kv137v \
    --LoginName Super \
    --ActionId LGIS \
    --StartTime 2026-10-08 00:00:00 \
    --EndTime 2026-10-14 00:00:00 \
    --PageIndex 1 \
    --PageSize 20 \
    --SortColumn EventTimeLocal \
    --SortDirection desc
```

Output: 
```
{
    "Response": {
        "InstanceId": "mssql-j8kv137v",
        "TotalCount": 122,
        "EventHistorySet": [
            {
                "LoginName": "Super",
                "ActionId": "LGIS",
                "ActionIdDesc": "LOGIN SUCCEEDED",
                "EventTimeUtc": "2026-10-09 06:30:17.303",
                "EventTimeLocal": "2026-10-09 14:30:17.303",
                "SessionId": 58,
                "HostName": "DESKTOP-ABC123",
                "ClientIp": "100.108.52.34",
                "ApplicationName": "SQLServerCEIP",
                "Succeeded": 1
            }
        ],
        "RequestId": "5729760c-db94-4c71-a1ee-ebd43adae189"
    }
}
```

