**Example 1: 获取SQL脚本列表**



Input: 

```
tccli databuddy ListQueries --cli-unfold-argument  \
    --WorkspaceId 17623497097012366 \
    --PageNumber 1 \
    --PageSize 100
```

Output: 
```
{
    "Response": {
        "Data": {
            "Items": [
                {
                    "QueryId": "871064780018728960",
                    "UpdateTime": "1785486027236"
                }
            ],
            "PageNumber": 1,
            "PageSize": 100,
            "TotalCount": "108",
            "TotalPageNumber": "0"
        },
        "RequestId": "f4720fd4-a224-4b39-ae5d-a90cac098781"
    }
}
```

