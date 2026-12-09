**Example 1: 创建用户组**



Input: 

```
tccli clb CreateUserGroup --cli-unfold-argument  \
    --ModelRouterId cmr-pm53f9c3 \
    --UserGroupName 核心业务组 \
    --Models deepseek-v3 \
    --IntentRouters ir-chat
```

Output: 
```
{
    "Response": {
        "UserGroupId": "ugrp-9f8e7d6c",
        "RequestId": "d81e7b1f-3587-491b-8556-9e47222fecfd"
    }
}
```

**Example 2: 创建用户组时配置用户组业务优先级**

创建用户组时配置用户组业务优先级

Input: 

```
tccli clb CreateUserGroup --cli-unfold-argument  \
    --ModelRouterId cmr-2kz060z2 \
    --UserGroupName qos-1201-other \
    --Models qos-1201-a \
    --Tags.0.TagKey huihui_test \
    --Tags.0.TagValue huihui_test \
    --QoSPriority 0
```

Output: 
```
{
    "Response": {
        "UserGroupId": "ugrp-acab17e1",
        "RequestId": "5d2da5ae-50b2-4a8d-9807-f3c1bf7632e6"
    }
}
```

