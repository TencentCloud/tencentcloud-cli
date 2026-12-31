**Example 1: 创建客户端证书示例**



Input: 

```
tccli cngw CreateCloudNativeAPIGatewayCertificate --cli-unfold-argument  \
    --CertId ZTQSzGeI \
    --GatewayId gateway-9a766f25 \
    --BindDomains client-cert-test \
    --Name client-cert-test \
    --CertType SVR \
    --CertUsage CLIENT
```

Output: 
```
{
    "Response": {
        "Result": {
            "Id": "66a8f259-a74b-4c4c-b72e-e6ea61131389"
        },
        "RequestId": "e965fe2a-1dea-4d5e-b33a-b36eb346f178"
    }
}
```

