**Example 1: 获取分析空间详情**

获取分析空间详情

Input: 

```
tccli databuddy GetAnalysisSpace --cli-unfold-argument  \
    --AnalysisSpaceId 868495281246203904 \
    --WorkspaceId 17678671667189298
```

Output: 
```
{
    "Response": {
        "Data": {
            "AnalysisSpaceId": "868495281246203904",
            "CreateTime": "1784873411035",
            "CreateUserUin": "700002164619",
            "Description": "分析空间描述",
            "ExampleQuestions": [
                "What data is available in this space and what analyses can be performed?"
            ],
            "KbId": "kb_eb944a86b8fc4d63a5aa1d0827a56416",
            "ModifyTime": "1784873411035",
            "Name": "分析空间名称",
            "PermissionInfo": {
                "AuthList": [
                    "analysis_space_view"
                ],
                "Permission": "MANAGE"
            },
            "SpaceType": 1,
            "UpdateUserUin": "700002164619"
        },
        "RequestId": "286fabe4-cd34-41ab-bd45-f9569edbe553"
    }
}
```

