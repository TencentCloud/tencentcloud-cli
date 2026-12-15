**Example 1: [自定义规则]-批量删除接口**



Input: 

```
tccli waf DeleteBatchCustomRule --cli-unfold-argument  \
    --DataType custom-rule \
    --IsDeleteAll 0 \
    --Ids 1 \
    --Filters.0.Name Domain \
    --Filters.0.Values www.example.com \
    --Filters.0.ExactMatch True
```

Output: 
```
{
    "Response": {
        "Res": "success",
        "RequestId": "91334a5a-1d24-42b9-998e-57e1490f9608"
    }
}
```

