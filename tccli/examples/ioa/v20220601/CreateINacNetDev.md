**Example 1: 示例**



Input: 

```
tccli ioa CreateINacNetDev --cli-unfold-argument  \
    --Name snownet987 \
    --Brand huawei \
    --Ip 2.2.2.3 \
    --Mac 22:22:22:22:22:23 \
    --CoAPort 3799 \
    --UseType 3 \
    --AuthAddress http://{ac-ip}:8000/login \
    --UsernameField username \
    --PasswordField password \
    --CustomField {\"k\":1}
```

Output: 
```
{
    "Response": {
        "Data": {
            "Id": 5
        },
        "RequestId": "9e3a8180-f1e9-46bc-aa2e-1d9a8f5d9c55"
    }
}
```

