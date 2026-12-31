**Example 1: AllocateGrouptoMember**



Input: 

```
tccli tbaas AllocateGrouptoMember --cli-unfold-argument  \
    --Module group \
    --Operation group_allocate_to_member \
    --ClusterId 251005746bc2g9najfrfo \
    --GroupId 383 \
    --MemberName 测试SDK \
    --MemberUin 304**4 \
    --MemberAppid 251**3 \
    --AllocateGroupId 384
```

Output: 
```
{
    "Response": {
        "RequestId": "2a042f2c-fb5c-4567-aefa-5de9db1900c6"
    }
}
```

