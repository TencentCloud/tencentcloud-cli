**Example 1: 创建 BYOK Model**



Input: 

```
tccli clb CreateModel --cli-unfold-argument  \
    --AccessType PrivateCustom \
    --ModelProvider openai \
    --ModelIds.0.ModelId gpt-40 \
    --Keys.0.ApiKey skey-xasd123fasdadcasdasasd \
    --Keys.0.Name ekko-test \
    --ServiceProviderName textbyok-publicbyok \
    --Protocol openai \
    --ApiBases.0.Protocol chat \
    --ApiBases.0.ApiBase https://example.com \
    --VerifySSL False \
    --CMRPrivateNetworkTunnelId pnt-lbepdi5o
```

Output: 
```
{
    "Response": {
        "KeyIds": [
            "mkey-oieh9r1e"
        ],
        "ServiceProviderId": "byok-m910btm4",
        "RequestId": "82771acb-a2fe-4c42-8f90-ba4b21ea67fe"
    }
}
```

**Example 2: 创建 TokenHub 内网接入 BYOK Model**

IntranetSite 也可传英文取值 Mainland Account (Guangzhou) - Pay-as-you-go，效果相同。

Input: 

```
tccli clb CreateModel --cli-unfold-argument  \
    --AccessType PublicCustom \
    --ConnectionType IntranetAccess \
    --IntranetSite 国内站（广州）· 按量计费 \
    --Capability chat \
    --ModelProvider tokenhub \
    --Protocol tokenhub \
    --ServiceProviderName tokenhub-intranet \
    --ModelIds.0.ModelId gpt-4o \
    --ModelIds.0.ModelAlias 4o \
    --ModelIds.0.InputModalities text \
    --Keys.0.ApiKey sk-xxxxxxxx \
    --Keys.0.Name tokenhub-key
```

Output: 
```
{
    "Response": {
        "KeyIds": [
            "mkey-xxxxxxxx"
        ],
        "ServiceProviderId": "byok-xxxxxxxx",
        "RequestId": "00000000-0000-0000-0000-000000000000"
    }
}
```

