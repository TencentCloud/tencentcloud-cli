**Example 1: 批量查询后付费资源状态**

对象存储异常检测后付费正常，Skill 安全检测后付费未开通。

Input: 

```
tccli csip DescribePostPayStatus --cli-unfold-argument  \
    --ModuleList COS_AUDIT_POST SKILL_SCAN_POST
```

Output: 
```
{
    "Response": {
        "Data": [
            {
                "Module": "COS_AUDIT_POST",
                "Status": "NORMAL",
                "ResourceId": "cos-audit-100-deal-001",
                "BeginTime": "2026-10-22T00:00:00Z",
                "InquireKeys": [
                    "sv_soccloud_dspm_cos_anomaly_pay_go"
                ]
            },
            {
                "Module": "SKILL_SCAN_POST",
                "Status": "NOT_OPENED",
                "ResourceId": "",
                "BeginTime": "1970-01-01T00:00:00Z",
                "InquireKeys": []
            }
        ],
        "RequestId": "5cd96106-1d72-466c-9bcf-9876543210ab"
    }
}
```

