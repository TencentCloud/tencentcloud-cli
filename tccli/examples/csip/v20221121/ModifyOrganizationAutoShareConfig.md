**Example 1: 关闭集团自动共享**

关闭自动共享，保留原有配置选项且不撤销已产生的共享

Input: 

```
tccli csip ModifyOrganizationAutoShareConfig --cli-unfold-argument  \
    --Enabled False
```

Output: 
```
{
    "Response": {
        "Result": 0,
        "Msg": "success",
        "RequestId": "b8f2c6d1-9064-4a53-8ff2-1c2f0e7a9d31"
    }
}
```

**Example 2: 开启集团自动共享**

共享全部集团账号 AKSK、DNS、SDL 三个模块的配额

Input: 

```
tccli csip ModifyOrganizationAutoShareConfig --cli-unfold-argument  \
    --Enabled True \
    --OwnerAppID 1302114615 \
    --AccountScope ALL \
    --ModuleList AKSK DNS SDL
```

Output: 
```
{
    "Response": {
        "Result": 0,
        "Msg": "success",
        "RequestId": "4a5e197b-1f6d-4e9f-8407-a2a54555716c"
    }
}
```

