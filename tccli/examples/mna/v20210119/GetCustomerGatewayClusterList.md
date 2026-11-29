**Example 1: 查询所有集群**



Input: 

```
tccli mna GetCustomerGatewayClusterList --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "ClusterList": [
            {
                "ClusterId": "clust********trhw6",
                "ClusterName": "jacky-******luster",
                "CreateTime": 1785132647,
                "GatewayList": [
                    {
                        "CreateTime": 1785144,
                        "GatewayId": "mpgw******b4u11",
                        "GatewayIp": "21.0.***.246",
                        "GatewayName": "multi***********t1-0",
                        "InstanceSize": 4,
                        "RegisterCenterUrl": "reg-*********.multipath.tencent-cloud.com:9300",
                        "Status": 1,
                        "TelemetryUrl": "21.0.21.***:65002",
                        "Token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJTdGFuZGFyZENsYWltcyI6eyJpYX****************************************************************************************************************************************JReE6p4S73tdcs1YFJ2UIc-U6YidE-yk6V-4",
                        "Username": "j***y"
                    }
                ],
                "InstanceCount": 1,
                "PublicIp": "39.156.***.229:443"
            }
        ],
        "TotalCount": 1,
        "RequestId": "31159f39-3adc-45cb-87ab-d946abe27067"
    }
}
```

