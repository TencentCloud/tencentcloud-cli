**Example 1: 创建IP地址模板**



Input: 

```
tccli fwm CreateAclTemplate --cli-unfold-argument  \
    --Scope 1 \
    --TemplateType 1 \
    --TemplateName two \
    --TemplateDesc two \
    --TemplateContent 1.1.1.1,2.2.2.2,10.0.0.0/24 \
    --IpVersion 0
```

Output: 
```
{
    "Response": {
        "TemplateId": "fwmipt-6punvxnm0y",
        "RequestId": "7e92638e-dd16-43d3-908d-b877e9456e1e"
    }
}
```

**Example 2: 创建端口模板**



Input: 

```
tccli fwm CreateAclTemplate --cli-unfold-argument  \
    --Scope 1 \
    --TemplateType 6 \
    --TemplateName four \
    --TemplateDesc four \
    --TemplateContent TCP:80 \
    --ProtocolType 4 \
    --IpVersion 0
```

Output: 
```
{
    "Response": {
        "TemplateId": "fwmpt-r8omyxx843",
        "RequestId": "a5364a5f-f238-4f6a-b4bb-858a8a15eaee"
    }
}
```

