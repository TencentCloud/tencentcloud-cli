**Example 1: 修改任务源库地址**



Input: 

```
tccli dts ModifySyncEndpointInfos --cli-unfold-argument  \
    --JobId sync-4hd52kel \
    --EndpointInfo.Region ap-guangzhou \
    --EndpointInfo.AccessType cvm \
    --EndpointInfo.DatabaseType tdsqlmysql \
    --EndpointInfo.Info.0.Role proxy \
    --EndpointInfo.Info.0.SetId set_1693279393_1(s1) \
    --EndpointInfo.Info.0.Ip 11.36.55.18 \
    --EndpointInfo.Info.0.Port 1444 \
    --EndpointInfo.Info.1.Role set \
    --EndpointInfo.Info.1.SetId set_1693279393_1(s1) \
    --EndpointInfo.Info.1.Ip 11.36.55.18 \
    --EndpointInfo.Info.1.Port 1445
```

Output: 
```
{
    "Response": {
        "RequestId": "49b9f2f0-36e1-11f0-8173-bd70e4a82e72"
    }
}
```

