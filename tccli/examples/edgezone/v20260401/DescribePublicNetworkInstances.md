**Example 1: 查询公网实例信息**



Input: 

```
tccli edgezone DescribePublicNetworkInstances --cli-unfold-argument  \
    --NetworkInstanceId epn-34c086be \
    --ZoneId ap-guangzhou-7
```

Output: 
```
{
    "Response": {
        "PublicNetworkInstanceSet": [
            {
                "AppId": "1374253837",
                "Bandwidth": null,
                "BgpAsNumber": null,
                "BgpNeighborAddress": {
                    "Ipv4": null,
                    "Ipv6": null
                },
                "BgpPassword": null,
                "CreatedAt": "2026-12-14T16:56:45",
                "InstanceType": "STANDARD",
                "Ipv4CidrSet": [
                    {
                        "Cidr": "175.43.207.192/27",
                        "Gateway": "175.43.207.193",
                        "VlanId": 299
                    }
                ],
                "Ipv4Count": 4,
                "Ipv6CidrSet": [
                    {
                        "Cidr": "2001:db8:99::/64",
                        "Gateway": "2001:db8:99::1"
                    }
                ],
                "Ipv6Count": 4,
                "Line": "CT",
                "NeighborRemoteAs": null,
                "NetworkInstanceId": "epn-34c086be",
                "NetworkInstanceName": "static-pub",
                "OspfAreaId": null,
                "OspfDeadInterval": null,
                "OspfHelloInterval": null,
                "OspfMd5Password": null,
                "OspfRouterId": null,
                "RouteMode": "STATIC",
                "ServerCount": 1,
                "TenantSideAs": null,
                "TencentSideAs": null,
                "UpdatedAt": "2026-12-14T16:56:45",
                "ZoneId": "ap-guangzhou-7"
            }
        ],
        "TotalCount": 1,
        "RequestId": "ce2a9455-ff1d-4578-b150-39fb11a4465d"
    }
}
```

