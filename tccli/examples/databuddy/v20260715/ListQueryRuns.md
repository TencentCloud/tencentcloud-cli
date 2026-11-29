**Example 1: 获取SQL脚本的所有运行记录**



Input: 

```
tccli databuddy ListQueryRuns --cli-unfold-argument  \
    --QueryId 831897538112569344 \
    --WorkspaceId 17697410068842890
```

Output: 
```
{
    "Response": {
        "Data": {
            "Items": [],
            "PageNumber": 0,
            "PageSize": 0,
            "TotalCount": "1",
            "TotalPageNumber": "0"
        },
        "RequestId": "9a4e2752-73a8-4fbe-bc1c-787344bd2e8a"
    }
}
```

