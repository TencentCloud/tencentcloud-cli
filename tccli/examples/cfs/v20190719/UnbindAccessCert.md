**Example 1: 解绑访问凭证**

解绑访问凭证

Input: 

```
tccli cfs UnbindAccessCert --cli-unfold-argument  \
    --CertId cfscert-1234abcd \
    --FileSystemId cfs-12345
```

Output: 
```
{
    "Response": {
        "RequestId": "fjo8aejo-fjei-32eu-2je9-fhue83nd81"
    }
}
```

