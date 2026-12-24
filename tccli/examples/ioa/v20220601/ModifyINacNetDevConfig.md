**Example 1: 示例**



Input: 

```
tccli ioa ModifyINacNetDevConfig --cli-unfold-argument  \
    --Id 9 \
    --Name test_xp \
    --Ip 1.4.2.1 \
    --Mac aa:bb:cc:dd:aa:aa \
    --CoAPort 3799 \
    --UseType 1 \
    --AuthAddress https://1.1.1.1 \
    --UsernameField username \
    --PasswordField userpassword \
    --Brand huawei
```

Output: 
```
{
    "Response": {
        "RequestId": "b8445be2-7b89-47dc-956f-28e6e7867a4d"
    }
}
```

