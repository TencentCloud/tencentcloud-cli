**Example 1: 查询 Realtime 配置信息**



Input: 

```
tccli tcb DescribePGRealtimeSettings --cli-unfold-argument  \
    --EnvId ma****-d1gwjmgcb793fde86
```

Output: 
```
{
    "Response": {
        "ConnectionPool": 2,
        "CreatedTime": "2026-10-13T08:32:58Z",
        "MaxBytesPerSecond": 100000,
        "MaxChannelsPerClient": 100,
        "MaxConcurrentUsers": 200,
        "MaxEventsPerSecond": 100,
        "MaxJoinsPerSecond": 100,
        "MaxPayloadSizeInKB": 3000,
        "MaxPresenceEventsPerSecond": 1000,
        "PostgresChangesPool": 4,
        "PresenceEnabled": false,
        "PrivateOnly": false,
        "Suspend": false,
        "UpdatedTime": "2026-10-15T07:11:16Z",
        "RequestId": "a29fc5ea-6396-44fe-bbc4-58ed86930ef0"
    }
}
```

