**Example 1: 使用已上传文件创建配置组新版本**

先调用 CreateLargeContentUpload 获取上传链接并完成配置文件上传，再在站点 zone-3yb6rlgk53dq 下配置组 ID 为 cg-3yb6w3782nj9 的配置组，使用返回的上传编号 cu-ls4gjuy5esifupg7tjng 创建新版本。

Input: 

```
tccli teo CreateConfigGroupVersion --cli-unfold-argument  \
    --ZoneId zone-3yb6i1gk53dq \
    --GroupId cg-3yb6w3782njo
```

Output: 
```
{
    "Response": {
        "VersionId": "ver-3yyablgt5odw",
        "RequestId": "f6a9a148-fab4-46cf-aafb-11f96ba03680"
    }
}
```

**Example 2: 基于指定版本创建配置组新版本**

在站点 zone-m2kplohsdc4b 下配置组 ID 为 cg-2p9unsmt54uw 的配置组创建一个来源于 ver-5ksglmhghsu3 版本的新版本。

Input: 

```
tccli teo CreateConfigGroupVersion --cli-unfold-argument  \
    --ZoneId zone-m2kplohsdc4b \
    --GroupId cg-2p9unsmt54uw \
    --SourceVersion ver-5ksglmhghsu3 \
    --Description created for openday \
    --Content {
  "FormatVersion": "1.0",
  "ZoneConfig": {
    "SmartRouting": {
      "Switch": "off"
    },
    "Cache": {
      "CustomTime": {
        "Switch": "on",
        "CacheTime": 604800
      }
    },
    "MaxAge": {
      "FollowOrigin": "on",
      "CacheTime": 600
    },
    "CacheKey": {
      "FullURLCache": "off",
      "QueryString": {
        "Switch": "on",
        "Action": "includeCustom",
        "Values": [
          "key1",
          "key2"
        ]
      },
      "IgnoreCase": "on"
    },
    "CachePrefresh": {
      "Switch": "off",
      "CacheTimePercent": 90
    },
    "OfflineCache": {
      "Switch": "on"
    },
    "Compression": {
      "Switch": "on",
      "Algorithms": [
        "brotli",
        "gzip"
      ]
    },
    "ImageOptimize": {
      "Switch": "off"
    },
    "ForceRedirectHTTPS": {
      "Switch": "on",
      "RedirectStatusCode": 302
    },
    "HSTS": {
      "Switch": "on",
      "IncludeSubDomains": "on",
      "Timeout": 16070400,
      "Preload": "on"
    },
    "TLSConfig": {
      "CipherSuite": "loose-v2023",
      "Version": [
        "TLSv1",
        "TLSv1.1",
        "TLSv1.2",
        "TLSv1.3"
      ]
    },
    "OCSPStapling": {
      "Switch": "off"
    },
    "HTTP2": {
      "Switch": "on"
    },
    "QUIC": {
      "Switch": "off"
    },
    "UpstreamHTTP2": {
      "Switch": "off"
    },
    "IPv6": {
      "Switch": "off"
    },
    "WebSocket": {
      "Switch": "on",
      "Timeout": 30
    },
    "PostMaxSize": {
      "Switch": "on",
      "MaxSize": 838860800
    },
    "ClientIPHeader": {
      "Switch": "off",
      "HeaderName": ""
    },
    "ClientIPCountry": {
      "Switch": "on",
      "HeaderName": "EO-Client-IPCountry"
    },
    "gRPC": {
      "Switch": "off"
    },
    "AccelerateMainland": {
      "Switch": "off"
    },
    "StandardDebug": {
      "Switch": "on",
      "AllowClientIPList": [
        "1.2.3.4"
      ],
      "Expires": "2023-11-04T04:46:28Z"
    }
  },
  "Rules": [
    {
      "RuleName": "未命名规则",
      "Branches": [
        {
          "Condition": "${http.request.host} matches '.*'",
          "Actions": [
            {
              "Name": "UpstreamURLRewrite",
              "Parameters": {
                "Type": "Path",
                "Action": "rmvPrefix",
                "Value": "/prefix"
              }
            }
          ],
          "SubRules": [
            {
              "Branches": [
                {
                  "Condition": "${http.request.file_extension} in ['.jpg']",
                  "Actions": [
                    {
                      "Name": "PostMaxSize",
                      "Parameters": {
                        "Switch": "on",
                        "MaxSize": 524288000
                      }
                    }
                  ]
                }
              ]
            },
            {
              "Branches": [
                {
                  "Condition": "${http.request.file_extension} in ['.png']",
                  "Actions": [
                    {
                      "Name": "PostMaxSize",
                      "Parameters": {
                        "Switch": "on",
                        "MaxSize": 209715200
                      }
                    }
                  ]
                }
              ]
            }
          ]
        }
      ]
    }
  ]
}
```

Output: 
```
{
    "Response": {
        "VersionId": "ver-5ksglmhghsuu",
        "RequestId": "5e0a2b4e-dw6d-4dsa-ac39-1706cbf8a703"
    }
}
```

