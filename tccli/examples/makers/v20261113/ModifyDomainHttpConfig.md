**Example 1: 修改域名 HTTP 配置**



Input: 

```
tccli makers ModifyDomainHttpConfig --cli-unfold-argument  \
    --ZoneId zone-3******l5b0k \
    --Domain capi-http-******************** \
    --Ipv6.Switch on \
    --Http2.Switch on \
    --OcspStapling.Switch on \
    --ForceRedirect.Switch on \
    --ForceRedirect.RedirectStatusCode 301 \
    --Hsts.Switch on \
    --Hsts.MaxAge 31536000 \
    --Hsts.IncludeSubDomains on \
    --Hsts.Preload on
```

Output: 
```
{
    "Response": {
        "RequestId": "00000000-0000-0000-0000-000000000000"
    }
}
```

