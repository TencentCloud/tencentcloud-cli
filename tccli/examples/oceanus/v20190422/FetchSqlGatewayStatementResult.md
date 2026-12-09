**Example 1: 查询Statement执行结果**

查询Statement执行结果

Input: 

```
tccli oceanus FetchSqlGatewayStatementResult --cli-unfold-argument  \
    --ClusterId cluster-x1 \
    --SessionId session-1 \
    --OperationHandleId o1 \
    --ResultUri r1
```

Output: 
```
{
    "Response": {
        "ErrorMessage": [
            "error1"
        ],
        "ResultType": "r1",
        "IsQueryResult": true,
        "ResultKind": "rr2",
        "Results": {
            "Columns": [
                {
                    "Name": "na1",
                    "LogicalType": {
                        "Type": "type1",
                        "NullAble": true,
                        "Length": 0
                    },
                    "Comment": "comment1"
                }
            ],
            "RowFormat": "rf1",
            "Data": [
                {
                    "Kind": "string",
                    "Fields": [
                        "name"
                    ]
                }
            ]
        },
        "NextResultUri": "n1",
        "RequestId": "r1"
    }
}
```

