**Example 1: 创建用户**



Input: 

```
tccli nexa CreateInstanceAccount --cli-unfold-argument  \
    --InstanceId tdsqlnexa-4m0uyqqyy2 \
    --Name test1 \
    --Password qwer@123
```

Output: 
```
{
    "Response": {
        "AccountId": "test1@%",
        "RequestId": "a580e028-552e-4534-af03-a00017fe2857"
    }
}
```

