**Example 1: 添加小程序认证方式**

添加小程序类型的身份源

Input: 

```
tccli tcb AddProvider --cli-unfold-argument  \
    --EnvId ****e*******k**a*e***262e8 \
    --Name.Message ****** \
    --ProviderType WX_MICRO_APP \
    --Id ****************** \
    --Config.ClientId ******** \
    --Config.ClientSecret ************ \
    --Config.TokenEndpoint https://api.weixin.qq.com/sns/jscode2session \
    --Config.UserinfoEndpoint https://api.weixin.qq.com/sns/userinfo \
    --Config.RequestParametersMap.ClientId appid \
    --Config.RequestParametersMap.ClientSecret secret \
    --Config.ResponseParametersMap.Sub openid \
    --Description.Message 应用引用此方式后，小程序可以通过微信手机号登录 \
    --ReuseUserId TRUE \
    --On TRUE \
    --AutoSignInWhenPhoneNumberMatch TRUE
```

Output: 
```
{
    "Response": {
        "RequestId": "2433a0ed-f623-4dc3-96ef-253131349627"
    }
}
```

**Example 2: 添加谷歌认证源**

添加谷歌认证源

Input: 

```
tccli tcb AddProvider --cli-unfold-argument  \
    --EnvId env-123 \
    --Name.Message 谷歌 \
    --ProviderType OAUTH \
    --Id google \
    --Picture https://qcloudimg.tencent-cloud.cn/raw/f3c2d4c33223231e42135df51723a59c.svg \
    --Config.ClientId example \
    --Config.ClientSecret example \
    --Config.Scope openid profile email \
    --Config.AuthorizationEndpoint https://accounts.google.com/o/oauth2/v2/auth \
    --Config.TokenEndpoint https://oauth2.googleapis.com/token \
    --Config.UserinfoEndpoint https://www.googleapis.com/oauth2/v3/userinfo \
    --Config.TokenEndpointAuthMethod CLIENT_SECRET_BASIC \
    --Config.RequestParametersMap.RegisterUserType externalUser \
    --TransparentMode FALSE \
    --Description.Message GitHub OAuth身份认证 \
    --On TRUE \
    --AutoSignInWhenEmailMatch TRUE \
    --AutoSignInWhenPhoneNumberMatch TRUE
```

Output: 
```
{
    "Response": {
        "RequestId": "7a3a7e6b-7982-4acd-bb52-206d6e57f2b7"
    }
}
```

**Example 3: 添加微信开放平台身份源**

添加微信开放平台身份源

Input: 

```
tccli tcb AddProvider --cli-unfold-argument  \
    --EnvId ****e*i*-***************** \
    --Name.Message 微信开放平台 \
    --ProviderType OAUTH \
    --Id wx_open \
    --Picture  \
    --Homepage  \
    --Config.ClientId **** \
    --Config.ClientSecret *** \
    --Config.Scope snsapi_login \
    --Config.AuthorizationEndpoint https://open.weixin.qq.com/connect/qrconnect \
    --Config.TokenEndpoint https://api.weixin.qq.com/sns/oauth2/access_token \
    --Config.UserinfoEndpoint https://api.weixin.qq.com/sns/userinfo \
    --Config.TokenEndpointAuthMethod CLIENT_SECRET_POST \
    --Config.RequestParametersMap.ClientId appid \
    --Config.RequestParametersMap.ClientSecret secret \
    --Config.ResponseParametersMap.Sub unionid \
    --Config.ResponseParametersMap.Name nickname \
    --Config.ResponseParametersMap.Picture headimgurl \
    --On TRUE
```

Output: 
```
{
    "Response": {
        "RequestId": "54626441-a826-433e-b3ea-75210e1770f5"
    }
}
```

**Example 4: 添加微信公众号身份源**

添加微信公众号登录身份源

Input: 

```
tccli tcb AddProvider --cli-unfold-argument  \
    --EnvId **-*********************** \
    --Name.Message 微信公众号 \
    --ProviderType WX_MP \
    --Id wx_mp \
    --Config.ClientId **** \
    --Config.ClientSecret ******* \
    --Config.Scope snsapi_userinfo \
    --Config.AuthorizationEndpoint https://open.weixin.qq.com/connect/oauth2/authorize \
    --Config.TokenEndpoint https://api.weixin.qq.com/sns/oauth2/access_token \
    --Config.UserinfoEndpoint https://api.weixin.qq.com/sns/userinfo \
    --On TRUE
```

Output: 
```
{
    "Response": {
        "RequestId": "4ee44273-ce79-4df9-a3f4-98c7ddb5ed3d"
    }
}
```

