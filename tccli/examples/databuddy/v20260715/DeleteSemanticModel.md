**Example 1: DeleteSemanticModel**



Input: 

```
tccli databuddy DeleteSemanticModel --cli-unfold-argument  \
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
                "OperationType": "DELETE",
                "Success": true
            },
            "Success": true,
            "Summary": {
                "FailedCount": 0,
                "OperationType": "DELETE",
                "SuccessCount": 1,
                "TotalItems": 1
            }
        },
        "RequestId": "b5071344-f409-4bba-987f-22ac16b98952"
    }
}
```

