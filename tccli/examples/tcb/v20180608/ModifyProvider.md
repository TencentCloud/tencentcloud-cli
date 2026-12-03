**Example 1: 修改谷歌认证源**

修改谷歌认证源

Input: 

```
tccli tcb ModifyProvider --cli-unfold-argument  \
    --EnvId lowcode-xxx \
    --Id google \
    --Name.Message Google \
    --Name.Localized.0.Locale zh \
    --Name.Localized.0.Message 谷歌 \
    --ProviderType OIDC \
    --Picture https://example.com/google.svg \
    --Homepage https://google.com \
    --Config.Issuer http://accounts.google.com \
    --Config.ResponseType id_token
```

Output: 
```
{
    "Response": {
        "RequestId": "74402479-adf8-47aa-9479-0dd0e922d024"
    }
}
```

**Example 2: 修改邮箱认证源**



Input: 

```
tccli tcb ModifyProvider --cli-unfold-argument  \
    --EnvId tcb-env-01 \
    --Id email \
    --EmailConfig.On FALSE \
    --EmailConfig.SmtpConfig.SenderAddress 123@qq.com \
    --EmailConfig.SmtpConfig.ServerHost smtp.qq.com \
    --EmailConfig.SmtpConfig.ServerPort 465 \
    --EmailConfig.SmtpConfig.AccountUsername 123@qq.com \
    --EmailConfig.SmtpConfig.AccountPassword xyzvyu \
    --EmailConfig.SmtpConfig.SecurityMode SSL
```

Output: 
```
{
    "Response": {
        "RequestId": "74402479-adf8-47aa-9479-0dd0e922d024"
    }
}
```

**Example 3: 编辑小程序登录身份源**



Input: 

```
tccli tcb ModifyProvider --cli-unfold-argument  \
    --EnvId ***f**i*****************e8 \
    --Id ****************** \
    --Name.Message ****** \
    --ProviderType WX_MICRO_APP \
    --Config.ClientId ** \
    --Config.ClientSecret ** \
    --Config.TokenEndpoint https://api.weixin.qq.com/sns/jscode2session \
    --Config.UserinfoEndpoint https://api.weixin.qq.com/sns/userinfo \
    --Config.RequestParametersMap.ClientId appid \
    --Config.RequestParametersMap.ClientSecret secret \
    --Config.ResponseParametersMap.Sub openid \
    --On TRUE \
    --Description.Message 应用引用此方式后，小程序可以通过微信手机号登录 \
    --ReuseUserId TRUE \
    --AutoSignInWhenPhoneNumberMatch TRUE
```

Output: 
```
{
    "Response": {
        "RequestId": "3e0fc620-fa7d-4d09-8548-3873726fa502"
    }
}
```

