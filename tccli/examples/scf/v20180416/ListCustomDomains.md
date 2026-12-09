**Example 1: 示例1**



Input: 

```
tccli scf ListCustomDomains --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "Domains": [
            {
                "CertConfig": {
                    "CertificateId": "ccccaas"
                },
                "Domain": "www.demo.com",
                "EndpointsConfig": [
                    {
                        "FunctionName": "test1",
                        "Namespace": "default",
                        "PathMatch": "/cc/",
                        "PathRewrite": [
                            {
                                "Path": "/cc/",
                                "Rewrite": "/$1",
                                "Type": "ExactRules"
                            }
                        ],
                        "Qualifier": "$LATEST"
                    }
                ],
                "Protocol": "HTTP&HTTPS",
                "WafConfig": {
                    "WafInstanceId": "",
                    "WafOpen": "CLOSE"
                }
            }
        ],
        "RequestId": "00000000-0000-4000-8000-000000000001",
        "Total": 1
    }
}
```

