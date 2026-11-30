**Example 1: 查询访问凭证列表**

查询访问凭证列表

Input: 

```
tccli cfs DescribeAccessCerts --cli-unfold-argument  \
    --Offset 0 \
    --Limit 10 \
    --CertDesc cfstest \
    --CertIds cfscert-123
```

Output: 
```
{
    "Response": {
        "RequestId": "fjo8aejo-fjei-32eu-2je9-fhue83nd81",
        "Certs": [
            {
                "CertId": "cfscert-123",
                "CertDesc": "cfstest",
                "Status": "Activated",
                "OperatorUin": "1123",
                "CertHash": "xyz123",
                "CreateTime": "2022-01-01 00:00:00",
                "UpdateTime": "2022-01-01 00:00:00",
                "BindFileSystems": [
                    {
                        "FileSystemId": "cfs-123",
                        "Status": "Activated",
                        "CreateTime": "2022-01-01 00:00:00",
                        "UpdateTime": "2022-01-01 00:00:00"
                    }
                ]
            }
        ],
        "TotalCount": 1
    }
}
```

