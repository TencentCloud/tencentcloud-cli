**Example 1: 下载访问凭证**

下载访问凭证

Input: 

```
tccli cfs DownloadAccessCert --cli-unfold-argument  \
    --CertId cfscert-1234abcd
```

Output: 
```
{
    "Response": {
        "RequestId": "fjo8aejo-fjei-32eu-2je9-fhue83nd81",
        "CertId": "cfscert-1234abcd",
        "CertData": "*"
    }
}
```

