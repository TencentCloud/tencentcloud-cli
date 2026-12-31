**Example 1: 查询安全组绑定实例示例**

查询安全组 sg-1a2b3c4d 绑定的云服务器实例ID列表

Input: 

```
tccli csip DescribeSecurityGroupBindCVMs --cli-unfold-argument  \
    --SecurityGroupID sg-*a2**c4d
```

Output: 
```
{
    "Response": {
        "InstanceIDs": [
            "ins-8*9b*c1*",
            "ins-2*3*4*5b"
        ],
        "TotalCount": 2,
        "RequestId": "5cd96106-1d72-466c-9bcf-9876543210ab"
    }
}
```

