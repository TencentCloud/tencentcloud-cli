**Example 1: 检验高危命令规则**



Input: 

```
tccli cwp CheckBashRuleParams --cli-unfold-argument  \
    --Rule **************************** \
    --Name mapleaa \
    --EventId 1098230 \
    --CheckField Name,Rule
```

Output: 
```
{
    "Response": {
        "RequestId": "d92d723e-4aac-4f4a-bbf9-e5430e29d289",
        "ErrCode": 2,
        "ErrMsg": "正则表达式与命令内容不匹配"
    }
}
```

