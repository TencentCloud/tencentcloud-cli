**Example 1: DeleteTags 示例**

删除标签示例

Input: 

```
tccli databuddy DeleteTags --cli-unfold-argument  \
    --WorkspaceId 17623497097012366 \
    --TagIds 384
```

Output: 
```
{
    "Response": {
        "Data": {
            "Message": "删除成功",
            "TagIds": [
                "384"
            ]
        },
        "RequestId": "example-req-id-001"
    }
}
```

