**Example 1: 修改弹性网卡属性**

修改弹性网卡属性。

Input: 

```
tccli vpc ModifyNetworkInterfaceAttribute --cli-unfold-argument  \
    --NetworkInterfaceId eni-emcijdrf \
    --NetworkInterfaceName eni-emcijdrf \
    --NetworkInterfaceDescription eni-emcijdrf
```

Output: 
```
{
    "Response": {
        "RequestId": "d788c349-f806-4778-9d42-89be6e4e8ab9"
    }
}
```

**Example 2: 修改弹性网卡连接跟踪超时时间**

只修改填写的字段，其余超时时间保持不变

Input: 

```
tccli vpc ModifyNetworkInterfaceAttribute --cli-unfold-argument  \
    --NetworkInterfaceId eni-emcijdrf \
    --ConnectionTrackingSpecification.TcpTimeWaitTimeout 30
```

Output: 
```
{
    "Response": {
        "RequestId": "d788c349-f806-4778-9d42-89be6e4e8ab9"
    }
}
```

