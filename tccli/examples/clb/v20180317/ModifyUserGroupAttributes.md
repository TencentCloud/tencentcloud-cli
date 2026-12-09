**Example 1: 修改用户组属性**



Input: 

```
tccli clb ModifyUserGroupAttributes --cli-unfold-argument  \
    --ModelRouterId cmr-pm53f9c3 \
    --UserGroupId ugrp-9f8e7d6c \
    --Models deepseek-v3
```

Output: 
```
{
    "Response": {
        "RequestId": "d81e7b1f-3587-491b-8556-9e47222fecfd"
    }
}
```

**Example 2: 修改用户组的业务优先级**

修改用户组的业务优先级

Input: 

```
tccli clb ModifyUserGroupAttributes --cli-unfold-argument  \
    --ModelRouterId cmr-2kz060z2 \
    --UserGroupId ugrp-2e34fbe3 \
    --QoSPriority 0
```

Output: 
```
{
    "Response": {
        "RequestId": "d66d9c47-dada-4273-ada5-513fc816e5b3"
    }
}
```

