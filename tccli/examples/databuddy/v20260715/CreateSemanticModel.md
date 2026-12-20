**Example 1: CreateSemanticModel**



Input: 

```
tccli databuddy CreateSemanticModel --cli-unfold-argument  \
    --YamlContent version: 1.0
model:
  name: wintersliu0902
  label:
    - wintersliu0902
  description: wintersliu0902
  type: DEF
  source: c4.wedata_dev.customer2
  filter: ''
  joins:
    - name: customer
      source: c4.wedata_dev.customer
      filter: ''
      on:
        - customer_id = customer_id \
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
                "OperationType": "CREATE",
                "Success": true
            },
            "Success": true,
            "Summary": {
                "FailedCount": 0,
                "OperationType": "CREATE",
                "SuccessCount": 1,
                "TotalItems": 1
            },
            "TaskId": "0",
            "TaskStatus": "",
            "ErrorMessage": "",
            "Models": [
                {
                    "Id": "418",
                    "ItemType": "MODEL",
                    "Name": "dim_user",
                    "OperationType": "CREATE",
                    "Success": true,
                    "ErrorMessage": ""
                }
            ],
            "Entities": [
                {
                    "Id": "620",
                    "ItemType": "ENTITY",
                    "Name": "user_entity",
                    "OperationType": "CREATE",
                    "Success": true,
                    "ErrorMessage": ""
                }
            ]
        },
        "RequestId": "3503e241-fc14-4c85-886d-0df0e2f5d41d"
    }
}
```

