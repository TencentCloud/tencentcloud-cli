**Example 1: 批量删除安全组**

批量删除安全组

Input: 

```
tccli vpc DeleteSecurityGroups --cli-unfold-argument  \
    --SecurityGroupIds sg-7aeajlxm
```

Output: 
```
{
    "Response": {
        "RequestId": "127ca891-ce28-49c9-8e28-575a94bf40ab"
    }
}
```

