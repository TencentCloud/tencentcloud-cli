**Example 1: 本接口（DescribeVpnGatewaySslServerLogs）用于查询SSL-VPN-SERVER日志。**



Input: 

```
tccli vpc DescribeVpnGatewaySslServerLogs --cli-unfold-argument  \
    --SslVpnServerId vpns-ct2e10gn \
    --StartTime 1546318202000 \
    --EndTime 1546318205000 \
    --Offset 0 \
    --Limit 5
```

Output: 
```
{
    "Response": {
        "TotalCount": 0,
        "Logs": [],
        "Timezone": "Asia/Shanghai",
        "RequestId": "14575305309"
    }
}
```

