**Example 1: 通过SSL平台证书更新**

通过SSL平台证书ID更新云原生网关证书。适用于证书已在SSL证书管理平台托管的场景，只需提供CertId即可完成更新，无需上传证书内容。

Input: 

```
tccli cngw ModifyCloudNativeAPIGatewayCertificate --cli-unfold-argument  \
    --GatewayId gateway-9abf3b79 \
    --Id f9a5d230-4fa6-4f45-86c3-c5f49d6ffc83 \
    --CertId 8RTlvcjR \
    --CertSource ssl
```

Output: 
```
{
    "Response": {
        "RequestId": "69515cd4-2ff3-45f8-a311-7f2d84cd4e0b"
    }
}
```

**Example 2: 通过自定义证书更新**

通过自定义证书私钥和PEM公钥内容更新云原生网关证书。适用于自签证书或未在SSL平台托管的证书，需同时提供Key（私钥）和Crt（证书公钥）。

Input: 

```
tccli cngw ModifyCloudNativeAPIGatewayCertificate --cli-unfold-argument  \
    --GatewayId gateway-9abf3b79 \
    --Id a1b2c3d4-e5f6-7890-abcd-ef1234567890 \
    --CertSource native \
    --Key -----BEGIN PRIVATE KEY-----
MIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgvQ...
-----END PRIVATE KEY----- \
    --Crt -----BEGIN CERTIFICATE-----
MIIBpTCCAUugAwIBAgIUVHl/M...
-----END CERTIFICATE-----
```

Output: 
```
{
    "Response": {
        "RequestId": "7a0625ee-3gg4-56g9-b422-8g3e95de5f1c"
    }
}
```

