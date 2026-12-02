**Example 1: DisableSemanticModel**



Input: 

```
tccli databuddy DisableSemanticModel --cli-unfold-argument  \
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
                "OperationType": "OFFLINE",
                "Success": true
            },
            "Success": true,
            "Summary": {
                "FailedCount": 0,
                "OperationType": "DISABLE",
                "SuccessCount": 1,
                "TotalItems": 1
            }
        },
        "RequestId": "bbc703d6-5502-4521-bbe2-4688c5e0eed6"
    }
}
```

