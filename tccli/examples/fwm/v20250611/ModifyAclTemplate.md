**Example 1: 编辑模板**



Input: 

```
tccli fwm ModifyAclTemplate --cli-unfold-argument  \
    --TemplateId fwmpt-r8omyxx843 \
    --TemplateName four \
    --TemplateDesc five \
    --TemplateContent TCP:443 \
    --ProtocolType 4
```

Output: 
```
{
    "Response": {
        "RequestId": "d29f5ef1-6bff-453e-a33b-f550ae00811e"
    }
}
```

