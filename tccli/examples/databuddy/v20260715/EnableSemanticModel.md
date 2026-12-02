**Example 1: EnableSemanticModel**



Input: 

```
tccli databuddy EnableSemanticModel --cli-unfold-argument  \
    --YamlContent models:
  - wintersliu0902
 \
    --WorkspaceId 17697410068842890
```

Output: 
```
{
    "Response": {
        "Data": {
            "Dimensions": [],
            "Message": "操作成功，共处理1个配置项",
            "Metrics": [],
            "Model": {
                "ErrorMessage": "",
                "Id": "418",
                "ItemType": "MODEL",
                "Name": "wintersliu0902",
                "OperationType": "ONLINE",
                "Success": true
            },
            "Success": true,
            "Summary": {
                "FailedCount": 0,
                "OperationType": "ENABLE",
                "SuccessCount": 1,
                "TotalItems": 1
            }
        },
        "RequestId": "27b52763-df18-4237-b891-27323fb8daf3"
    }
}
```

