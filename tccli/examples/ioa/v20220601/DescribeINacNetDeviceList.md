**Example 1: 示例**



Input: 

```
tccli ioa DescribeINacNetDeviceList --cli-unfold-argument  \
    --Condition.Filters.0.Field UseType \
    --Condition.Filters.0.Operator eq \
    --Condition.Filters.0.Values 1 \
    --Condition.PageSize 12 \
    --Condition.PageNum 1
```

Output: 
```
{
    "Response": {
        "Data": {
            "Count": 2,
            "NetDeviceList": [
                {
                    "AuthAddress": "http://{ac-ip}:8000/login",
                    "Brand": "huawei",
                    "CoAPort": 3799,
                    "CustomField": "1231\n2342\n35435\n",
                    "Id": 8,
                    "Ip": "7.7.7.7",
                    "Mac": "21:22:22:22:22:22",
                    "Name": "hilbertyang002",
                    "PasswordField": "password",
                    "Secret": "",
                    "UseType": [
                        2
                    ],
                    "UsernameField": "username"
                }
            ],
            "RadiusList": [
                {
                    "EmployeeAccountingPort": 1813,
                    "EmployeeAuthPort": 1812,
                    "GuestAccountingPort": 3813,
                    "GuestAuthPort": 3812,
                    "Ip": "192.168.0.13",
                    "Name": "test111",
                    "WiredAccountingPort": 2813,
                    "WiredAuthPort": 2812
                }
            ]
        },
        "RequestId": "bbd37ff0-e380-4abe-a849-bcb63c99e198"
    }
}
```

