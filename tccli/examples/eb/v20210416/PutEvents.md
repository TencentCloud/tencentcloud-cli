**Example 1: 事件投递**

事件投递

Input: 

```
tccli eb PutEvents --cli-unfold-argument  \
    --EventList.0.Data string \
    --EventList.0.Type string \
    --EventList.0.Source string \
    --EventList.0.Subject qcs::dts:ap-guangzhou:appid12312/uid1250000000:xxx \
    --EventList.1.Data string \
    --EventList.1.Type string \
    --EventList.1.Source string \
    --EventList.1.Subject qcs::dts:ap-guangzhou:appid12312/uid1250000000:xxx \
    --EventBusId string
```

Output: 
```
{
    "Response": {
        "RequestId": "156e570a-77bf-4e86-88d1-af64ab1dafba",
        "EventList": [
            {
                "Id": "a449f37d-fa92-4dc8-8f69-d94be3bfadb3"
            }
        ]
    }
}
```

