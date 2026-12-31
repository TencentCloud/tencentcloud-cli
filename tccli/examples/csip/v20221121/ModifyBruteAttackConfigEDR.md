**Example 1: 修改密码破解配置**

修改密码破解配置

Input: 

```
tccli csip ModifyBruteAttackConfigEDR --cli-unfold-argument  \
    --Rules.0.TimeRange 10 \
    --Rules.0.LoginFailTimes 10 \
    --BanByRule 1 \
    --BanBlackIp 1 \
    --BanVulIp 1 \
    --BanTtl 4500 \
    --CustomScope 1 \
    --SystemScope 1 \
    --OpenSmartMode 1 \
    --MemberId mem-tencent-e74488e0ba0cd8fe
```

Output: 
```
{
    "Response": {
        "RequestId": "f91131f0-ec6e-4d96-be0c-cc750ddfd19e"
    }
}
```

