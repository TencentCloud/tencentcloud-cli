**Example 1: 更新第三方资源组独立容器网络配置**



Input: 

```
tccli tione ModifyBillingResourceGroupContainerNetwork --cli-unfold-argument  \
    --ResourceGroupId rsg-t6sfv45m \
    --ContainerNetworkConfig.Enabled True \
    --ContainerNetworkConfig.ContainerCidr 10.10.20.0/24 \
    --ContainerNetworkConfig.RdmaCidr 172.16.1.0/24 \
    --ContainerNetworkConfig.RdmaDeviceList mlx5_0
```

Output: 
```
{
    "Response": {
        "ResourceGroupId": "rsg-t6sfv45m",
        "RequestId": "6e42b392-8ffd-474a-9c12-30da4659599f"
    }
}
```

