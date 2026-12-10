**Example 1: 示例1 查询实例连接信息**

<p>Nexa 固定返回 4 个连接方式；未开启的条目 Address 为空，需调 EnableInstanceConnection 开通</p>

Input: 

```
tccli nexa DescribeInstanceConnection --cli-unfold-argument  \
    --InstanceId tdsqlnexa-21zz6caq8y
```

Output: 
```
{
    "Response": {
        "Nexa": [
            {
                "Name": "MySQL",
                "Title": "MySQL 协议",
                "Description": "兼容 MySQL 8.0，适用于标准 SQL 读写与既有 MySQL 客户端 / 生态工具直连",
                "Address": "172.16.0.17:3306",
                "Status": "opened",
                "StatusDesc": "已开启"
            },
            {
                "Name": "ArrowFlightSQL",
                "Title": "Arrow Flight SQL",
                "Description": "以 Arrow Schema + RecordBatch 交互，完整表达 vector / array / list / map / struct 等复杂类型，可用通用 ADBC 客户端接入",
                "Address": "",
                "Status": "opening",
                "StatusDesc": "开启中"
            },
            {
                "Name": "LanceDB",
                "Title": "LanceDB HTTP",
                "Description": "非 SQL 检索接口，查询不经过 SQL 引擎，适用于向量 / 关键词检索与 RAG，并支持 Branch / Version / Tag 等能力",
                "Address": "",
                "Status": "closed",
                "StatusDesc": "未开启"
            },
            {
                "Name": "IcebergREST",
                "Title": "Lance/Iceberg REST HTTP",
                "Description": "支持 Lance / Iceberg 双表格式读写，Spark、Flink、Ray 等引擎配置本地地址即可接入",
                "Address": "",
                "Status": "closed",
                "StatusDesc": "未开启"
            }
        ],
        "Search": [
            {
                "Name": "OpenSearch",
                "Title": "OpenSearch RESTful 协议",
                "Description": "全面兼容 OpenSearch 客户端 / SDK，可直接复用现有生态工具",
                "Address": "172.16.0.17:9200",
                "Status": "opened",
                "StatusDesc": "已开启"
            }
        ],
        "Analysis": [
            {
                "Name": "MySQL",
                "Title": "MySQL 协议",
                "Description": "OLAP 直连，适用于多维聚合分析与报表查询",
                "Address": "172.16.0.17:6008",
                "Status": "opened",
                "StatusDesc": "已开启"
            }
        ],
        "WideTable": [],
        "RequestId": "8091ed69-3838-4980-b333-761ba748e701"
    }
}
```

