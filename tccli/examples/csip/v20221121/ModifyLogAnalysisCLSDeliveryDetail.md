**Example 1: ModifyLogAnalysisCLSDeliveryDetail**

只保存CLS投递规则

Input: 

```
tccli csip ModifyLogAnalysisCLSDeliveryDetail --cli-unfold-argument  \
    --DeliveryCategories.0.Product cfw \
    --DeliveryCategories.0.LogCategory access_control \
    --DeliveryCategories.0.Switch 1 \
    --DeliveryCategories.0.RuleGroups.0.LogSubCategory nat_acl \
    --DeliveryCategories.0.RuleGroups.0.IsAllSubCategory 0 \
    --DeliveryCategories.0.RuleGroups.0.Region ap-guangzhou \
    --DeliveryCategories.0.RuleGroups.0.LogsetId 78-12-64578 \
    --DeliveryCategories.0.RuleGroups.0.LogsetName waf日志 \
    --DeliveryCategories.0.RuleGroups.0.TopicId topic-b352hym6 \
    --MemberId mem-*********************a1a
```

Output: 
```
{
    "Response": {
        "RequestId": "08006941-4293-4ace-9f7e-72e1dc248205"
    }
}
```

