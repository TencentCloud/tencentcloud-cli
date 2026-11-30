**Example 1: 删除访问凭证**

删除访问凭证

Input: 

```
tccli cfs DeleteAccessCert --cli-unfold-argument  \
    --CertId cfscert-1234abcd
```

Output: 
```
{
    "Response": {
        "RequestId": "fjo8aejo-fjei-32eu-2je9-fhue83nd81",
        "CertId": "cfscert-1234abcd"
    }
}
```

