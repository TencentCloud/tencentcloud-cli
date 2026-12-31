**Example 1: 获取域名访问控制ip信息**



Input: 

```
tccli live DescribeDomainBlackWhiteIpList --cli-unfold-argument  \
    --Domain xx.com
```

Output: 
```
{
    "Response": {
        "Action": "open",
        "Ips": "117.28.168.117",
        "Type": 0,
        "RequestId": "xx-requestid",
        "Status": "stop"
    }
}
```

