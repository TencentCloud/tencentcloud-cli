**Example 1: 修改标签**

修改标签

Input: 

```
tccli databuddy UpdateTags --cli-unfold-argument  \
    --WorkspaceId 17697667906247629 \
    --Tags.0.TagId 429 \
    --Tags.0.Name rename_tag \
    --Tags.0.Description update描述 \
    --Tags.0.Control 3 \
    --Tags.0.TagValues.0.TagValueId 324 \
    --Tags.0.TagValues.0.TagValue hello \
    --Tags.0.TagValues.0.Weight 4 \
    --Tags.0.TagValues.0.DeleteFlag False
```

Output: 
```
{
    "Response": {
        "Data": {
            "Message": "更新成功",
            "TagIds": [
                "429"
            ]
        },
        "RequestId": "4a3d832e-c371-4d55-a4a8-94bf39644851"
    }
}
```

