**Example 1: 查询证书列表示例**



Input: 

```
tccli cngw DescribeCloudNativeAPIGatewayCertificates --cli-unfold-argument  \
    --GatewayId gateway-9a766f25 \
    --Limit 10 \
    --Offset 0 \
    --CertType CA
```

Output: 
```
{
    "Response": {
        "Result": {
            "CertificatesList": [
                {
                    "BindDomains": null,
                    "CertId": "ZVx2ZxjC",
                    "CertSource": "ssl",
                    "CertType": "CA",
                    "CertUsage": "",
                    "CreateTime": "2026-07-25 18:41:36",
                    "Crt": "-----BEGIN CERTIFICATE-----\nMIIDFTCCAf2gAwIBAgIUBNqgx7eFK5C*********xh5KjBIwDQYJKoZIhvcNAQEL\nBQAwGjEYMBYGA1UEAwwPbWNwLWRlbW8tY2EtdjEyMB4XDTI2MDcyNjE1*******************zE1MzQyOFowGjEYMBYGA1UEAwwPbWNwLWRlbW8tY2EtdjEyMIIBIjAN\nBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEA09uN/M6GASAaFLvEs2JYlg/MZ4FD\nEj*v*******3********51tpg8/+aDHg0CEoc4VWUcQZbe*********iIECiGTJC\n6LqidtsjG9t3DNDe6HdE2PBHrnOfiZJvW0yfw0s/PZEEnvAi3t8F29AcyhMfAy69\n5/9ZFN4gymVxkoZ/cMjeqHvBChG0zRgJOipWQ8RX30WT2OkIQjL1urUGvwtMoS8p\nepEeSntsQsR2FWvXlCuCpmHwCoJRQiBcnqX1zZppuSbl6VwucHRVOEz79QVRQ1pU\nyPiEQhUl8uOhFAmpAzTQ6kibmGkbrTInZB+qXYu3R0i8MBTQw1yHr0gSzQIDAQAB\no1MwUTAdBgNVHQ4EFgQUpmipk914TXdHq443JH84xbfUKUowHwYDVR0jBBgwFoAU\npmipk914TXdHq443JH84xbfUKUowDwYDVR0TAQH/BAUwAwEB/zANBgkqhkiG9w0B\nAQsFAAOCAQEAqaOI0MOyx6KgSlKU9bFT+swPpO6vUrJJlY71tQJDQ9hrlCnn/V/+\nqTo0FUdmlzj+6bNkjXBuLMEmvZ0s9XUqI1O5NLIu6G2815KK2+vtado6JXS9gtEv\nFwBQ8iQIpnQme0vb//B3DaTluIIhcnnoK48C3DrR1Nth8hsutjNWllQTUwjw86UU\nszHU+jNQHJ0LwFDI6dCOkMqjEh9pUes4RQTDMRpNZQ6KylMFm7bu+x9QbngMMGRy\nh6bZtvmI4Akqf9ggoYJ6mPfAQjgl8cGDLooY1c8aQ+0gdqGihV18E1SmKX6WlkQl\n+yHE9j5FoEKx29C6cqqWJ1oi8qwtTNsYIQ==\n-----END CERTIFICATE-----",
                    "ExpireTime": "2036-07-23 15:34:28",
                    "Id": "2946a9e3-8e50-47f9-bf2b-46026ca7c337",
                    "IssueTime": "2026-07-26 15:34:28",
                    "Key": null,
                    "Name": "sse-ca",
                    "ReferCount": 3,
                    "Status": "active"
                }
            ],
            "Pages": 1,
            "Total": 4
        },
        "RequestId": "2f871a6b-5b92-4901-9870-650e2414e8a6"
    }
}
```

