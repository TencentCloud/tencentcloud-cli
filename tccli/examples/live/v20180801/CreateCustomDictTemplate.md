**Example 1: 示例**



Input: 

```
tccli live CreateCustomDictTemplate --cli-unfold-argument  \
    --CustomDictTemplate.Name termbase \
    --CustomDictTemplate.Description Description \
    --CustomDictTemplate.Type term \
    --CustomDictTemplate.Source zh \
    --CustomDictTemplate.Target en \
    --CustomDictTemplate.Reversible False \
    --CustomDictTemplate.TermPhrase.0.Source 计算机 \
    --CustomDictTemplate.TermPhrase.0.Target computer
```

Output: 
```
{
    "Response": {
        "RequestId": "9dd231eb-2ed3-4822-9366-07de55b310d0",
        "TemplateId": 8388609
    }
}
```

