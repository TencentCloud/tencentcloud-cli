**Example 1: 获取SQL脚本运行记录的结果**



Input: 

```
tccli databuddy GetQueryRun --cli-unfold-argument  \
    --ExecutionId 8862efce8f0411f19e9c5254001f81ed \
    --RunId 6820260803142824038 \
    --WorkspaceId 17697410068842890
```

Output: 
```
{
    "Response": {
        "Data": {
            "Content": "",
            "CostTime": "0",
            "CreateTime": "",
            "DashBoardConf": "",
            "Data": "",
            "ResultFilePath": "",
            "ResultSchema": [],
            "TotalCount": "0"
        },
        "RequestId": "c76543af-c89d-4730-adb1-10a29bcb277f"
    }
}
```

