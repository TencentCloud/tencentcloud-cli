**Example 1: DescribeBaselineList**



Input: 

```
tccli tione DescribeBaselineList --cli-unfold-argument  \
    --TiProjectId 0 \
    --Offset 0 \
    --Limit 1
```

Output: 
```
{
    "Response": {
        "BaselineList": [
            {
                "AdministratorList": [],
                "BaselineId": "eval-**************",
                "Category": "QUALITY",
                "CreateTime": "2026-04-27T06:36:09Z",
                "Creator": {
                    "SubUin": "************",
                    "SubUinName": "**********"
                },
                "Description": "",
                "EvaluationSetBaselineList": [],
                "ModelName": "*",
                "Name": "foobarbaz",
                "Source": "SUPPLIER",
                "SupplierName": "OpenAI",
                "TaskId": "",
                "UpdateTime": "2026-04-27T06:36:09Z"
            }
        ],
        "ModelNameList": [
            "*"
        ],
        "SupplierList": [
            "***"
        ],
        "TotalCount": 33,
        "RequestId": "36703a2c-da03-4db6-bf20-194d9ac2669d"
    }
}
```

