**Example 1: 查询分析空间列表**

查询分析空间列表

Input: 

```
tccli databuddy ListAnalysisSpaces --cli-unfold-argument  \
    --WorkspaceId 17678671667189298 \
    --SpaceType 1 \
    --PageNumber 1 \
    --PageSize 10
```

Output: 
```
{
    "Response": {
        "Data": {
            "Items": [
                {
                    "AnalysisSpaceId": "868502852862504960",
                    "CreateTime": "1784875216217",
                    "CreateUserUin": "700002164619",
                    "Description": "",
                    "Name": "jademaTest0724cq2",
                    "SpaceType": 1
                }
            ],
            "PageNumber": 1,
            "PageSize": 10,
            "TotalCount": 39,
            "TotalPageNumber": 4
        },
        "RequestId": "c8f2a9d1-3afe-4b7a-b624-5e63f829fe33"
    }
}
```

