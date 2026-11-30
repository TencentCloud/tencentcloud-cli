**Example 1: 获取实时会话流信息**



Input: 

```
tccli live DescribeAvatarRealtimeSession --cli-unfold-argument  \
    --ChannelId vidu_s2_avatar_test
```

Output: 
```
{
    "Response": {
        "CallMode": "video",
        "ChannelId": "vidu_s2_avatar_test",
        "CreatedAt": "1794291661",
        "EndTime": "0",
        "LiveId": "1017622645455200256",
        "StartTime": "1794291663",
        "Status": "on_live",
        "TraceId": "d113dfbb2639833a35e2e755a730a616",
        "RequestId": "beceec38-f161-44a8-b878-37d92de90c98"
    }
}
```

