**Example 1: 账号列表**



Input: 

```
tccli nexa DescribeInstanceAccounts --cli-unfold-argument  \
    --InstanceId tdsqlnexa-4m0uyqqyy2 \
    --Name test1
```

Output: 
```
{
    "Response": {
        "Items": [
            {
                "Host": "%",
                "Name": "test1",
                "Status": "normal"
            }
        ],
        "TotalCount": 1,
        "RequestId": "d7701270-770c-4f1f-a804-5bcfe24a4504"
    }
}
```

