**Example 1: 查询mysql活跃会话**

查询mysql活跃会话

Input: 

```
tccli dbbrain DescribeProcessListV2 --cli-unfold-argument  \
    --Product mysql \
    --InstanceId cdb-addzcxbs \
    --Limit 20 \
    --Statistics True \
    --Mysql.User root \
    --Mysql.Host 10.0.0.46:40216 \
    --Mysql.Db sbtest \
    --Mysql.Command Query \
    --Mysql.Id 1004869 \
    --Mysql.State executing
```

Output: 
```
{
    "Response": {
        "MysqlResult": {
            "ProcessList": [
                {
                    "Command": "Query",
                    "DB": "sbtest",
                    "Host": "10.0.0.46:40216",
                    "ID": "1004869",
                    "Info": "SELECT COUNT(*) FROM sbtest1 WHERE id > 1083360 AND c LIKE 'av%' UNION ALL SELECT COUNT(*) FROM sbtest1 WHERE id > 1445942 AND c LIKE '%0x'",
                    "SqlType": "SELECT",
                    "State": "executing",
                    "Time": "139",
                    "User": "root"
                }
            ],
            "ProcessStatistics": {
                "DBStatistics": [
                    {
                        "Count": 1,
                        "DB": "sbtest",
                        "Running": 1,
                        "TimeAvg": 139
                    }
                ],
                "HostStatistics": [
                    {
                        "Count": 1,
                        "Host": "10.0.0.46",
                        "Running": 1,
                        "TimeAvg": 139
                    }
                ],
                "SqlTplStatistics": [
                    {
                        "Count": 1,
                        "Running": 1,
                        "SchemaExample": "sbtest",
                        "SqlExample": "SELECT COUNT(*) FROM sbtest1 WHERE id > 1083360 AND c LIKE 'av%' UNION ALL SELECT COUNT(*) FROM sbtest1 WHERE id > 1445942 AND c LIKE '%0x'",
                        "SqlTpl": "select count(*) from sbtest1 where id > ? and c like ? union all select count(*) from sbtest1 where id > ? and c like ?",
                        "SqlType": "SELECT",
                        "TimeAvg": 139,
                        "TimeMax": 139,
                        "TimeSum": 139
                    }
                ],
                "UserStatistics": [
                    {
                        "Count": 1,
                        "Running": 1,
                        "TimeAvg": 139,
                        "User": "root"
                    }
                ]
            }
        },
        "RequestId": "2badebf8-73e0-4c99-98b2-92fc954e2f93"
    }
}
```

**Example 2: 查询pg实例会话**

查询pg实例会话

Input: 

```
tccli dbbrain DescribeProcessListV2 --cli-unfold-argument  \
    --Product postgres \
    --InstanceId postgres-gq5k0y66 \
    --Limit 20 \
    --Statistics True \
    --Postgres.State active \
    --Postgres.Pid 29035 \
    --Postgres.Host 10.0.0.14 \
    --Postgres.DbName postgres \
    --Postgres.UserName admin \
    --Postgres.AppName psql
```

Output: 
```
{
    "Response": {
        "PostgresResult": {
            "ProcessList": {
                "Data": [
                    {
                        "AppName": "psql",
                        "ClientPort": "35088",
                        "DB": "postgres",
                        "Host": "10.0.0.14",
                        "Info": "DO $$\nDECLARE\n    i INT;\n    nested_json JSONB;\nBEGIN\n    FOR i IN 1..200000 LOOP\n        -- 构造嵌套JSONB（增加解析耗时）\n        nested_json = jsonb_build_object(\n            'profile', jsonb_build_object('level', (i%10)+1, 'active', (i%2=0)),\n            'history', ARRAY[random()*100, random()*200, random()*300]\n        );\n        INSERT INTO slow_log_demo_bdbc929e2acf4b07 (name, age, score, tags, info)\n        VALUES (\n            'User_' || LPAD(i::TEXT, 8, '0'),  -- 8位编号姓名\n            FLOOR(RANDOM()*60)+20,  -- 年龄20-79\n            ROUND((RANDOM()*1000)::NUMERIC, 2),  -- 分数0-1000\n            ARRAY['tag'||(i%10), 'type'||(i%5), 'group'||(i%3)],  -- 3元素数组\n            nested_json\n        );\n        PERFORM pg_sleep(0.2);  -- 每行休眠0.2秒，20万行≈11小时？不，实际循环会分批，这里仅为示例，可调整\n        -- 优化：每1000行休眠1秒（避免总耗时过长），此处演示极端情况\n        IF i % 1000 = 0 THEN\n            PERFORM ",
                        "PID": "29035",
                        "SqlId": "-3688696628780506600",
                        "State": "active",
                        "StatementStart": "2026-08-27T09:27:08.088971+08:00",
                        "TimeSec": "6844.880237",
                        "User": "admin"
                    }
                ],
                "Names": [
                    "PID"
                ]
            },
            "ProcessStatistics": {
                "DBStatistics": [
                    {
                        "Count": 1,
                        "DB": "postgres",
                        "Running": 1,
                        "TimeAvg": 6844
                    }
                ],
                "HostStatistics": [
                    {
                        "Count": 1,
                        "Host": "10.0.0.14",
                        "Running": 1,
                        "TimeAvg": 6844
                    }
                ],
                "SqlTplStatistics": [
                    {
                        "Count": 1,
                        "Running": 1,
                        "SchemaExample": "postgres",
                        "SqlExample": "DO $$\nDECLARE\n    i INT;\n    nested_json JSONB;\nBEGIN\n    FOR i IN 1..200000 LOOP\n        -- 构造嵌套JSONB（增加解析耗时）\n        nested_json = jsonb_build_object(\n            'profile', jsonb_build_object('level', (i%10)+1, 'active', (i%2=0)),\n            'history', ARRAY[random()*100, random()*200, random()*300]\n        );\n        INSERT INTO slow_log_demo_bdbc929e2acf4b07 (name, age, score, tags, info)\n        VALUES (\n            'User_' || LPAD(i::TEXT, 8, '0'),  -- 8位编号姓名\n            FLOOR(RANDOM()*60)+20,  -- 年龄20-79\n            ROUND((RANDOM()*1000)::NUMERIC, 2),  -- 分数0-1000\n            ARRAY['tag'||(i%10), 'type'||(i%5), 'group'||(i%3)],  -- 3元素数组\n            nested_json\n        );\n        PERFORM pg_sleep(0.2);  -- 每行休眠0.2秒，20万行≈11小时？不，实际循环会分批，这里仅为示例，可调整\n        -- 优化：每1000行休眠1秒（避免总耗时过长），此处演示极端情况\n        IF i % 1000 = 0 THEN\n            PERFORM ",
                        "SqlTpl": "DO $$\nDECLARE\n    i INT;\n    nested_json JSONB;\nBEGIN\n    FOR i IN 1..200000 LOOP\n        -- 构造嵌套JSONB（增加解析耗时）\n        nested_json = jsonb_build_object(\n            'profile', jsonb_build_object('level', (i%10)+1, 'active', (i%2=0)),\n            'history', ARRAY[random()*100, random()*200, random()*300]\n        );\n        INSERT INTO slow_log_demo_bdbc929e2acf4b07 (name, age, score, tags, info)\n        VALUES (\n            'User_' || LPAD(i::TEXT, 8, '0'),  -- 8位编号姓名\n            FLOOR(RANDOM()*60)+20,  -- 年龄20-79\n            ROUND((RANDOM()*1000)::NUMERIC, 2),  -- 分数0-1000\n            ARRAY['tag'||(i%10), 'type'||(i%5), 'group'||(i%3)],  -- 3元素数组\n            nested_json\n        );\n        PERFORM pg_sleep(0.2);  -- 每行休眠0.2秒，20万行≈11小时？不，实际循环会分批，这里仅为示例，可调整\n        -- 优化：每1000行休眠1秒（避免总耗时过长），此处演示极端情况\n        IF i % 1000 = 0 THEN\n            PERFORM ",
                        "TimeAvg": 6844,
                        "TimeMax": 6844,
                        "TimeSum": 6844
                    }
                ],
                "UserStatistics": [
                    {
                        "Count": 1,
                        "Running": 1,
                        "TimeAvg": 6844,
                        "User": "admin"
                    }
                ]
            }
        },
        "RequestId": "adf76468-1b9a-47e7-b262-a4fc107089c3"
    }
}
```

**Example 3: 查询实例会话列表**

查询postgres实时会话列表

Input: 

```
tccli dbbrain DescribeProcessListV2 --cli-unfold-argument  \
    --Product postgres \
    --InstanceId postgres-gq5k0y66 \
    --Limit 20 \
    --Statistics True
```

Output: 
```
{
    "Response": {
        "PostgresResult": {
            "ProcessList": {
                "Data": [
                    {
                        "AppName": "psql",
                        "ClientPort": "53464",
                        "DB": "postgres",
                        "Host": "10.0.0.14",
                        "Info": "DO $$\nDECLARE\n    i INT;\n    nested_json JSONB;\nBEGIN\n    FOR i IN 1..200000 LOOP\n        -- 构造嵌套JSONB（增加解析耗时）\n        nested_json = jsonb_build_object(\n            'profile', jsonb_build_object('level', (i%10)+1, 'active', (i%2=0)),\n            'history', ARRAY[random()*100, random()*200, random()*300]\n        );\n        INSERT INTO slow_log_demo_f396035540ac4d01 (name, age, score, tags, info)\n        VALUES (\n            'User_' || LPAD(i::TEXT, 8, '0'),  -- 8位编号姓名\n            FLOOR(RANDOM()*60)+20,  -- 年龄20-79\n            ROUND((RANDOM()*1000)::NUMERIC, 2),  -- 分数0-1000\n            ARRAY['tag'||(i%10), 'type'||(i%5), 'group'||(i%3)],  -- 3元素数组\n            nested_json\n        );\n        PERFORM pg_sleep(0.2);  -- 每行休眠0.2秒，20万行≈11小时？不，实际循环会分批，这里仅为示例，可调整\n        -- 优化：每1000行休眠1秒（避免总耗时过长），此处演示极端情况\n        IF i % 1000 = 0 THEN\n            PERFORM ",
                        "PID": "5729",
                        "SqlId": "-3688696628780506600",
                        "State": "active",
                        "StatementStart": "2026-08-25T20:20:19.343379+08:00",
                        "TimeSec": "3408.955652",
                        "User": "admin"
                    }
                ],
                "Names": [
                    "PID"
                ]
            },
            "ProcessStatistics": {
                "DBStatistics": [
                    {
                        "Count": 1,
                        "Running": 1,
                        "TimeAvg": 3408
                    }
                ],
                "HostStatistics": [
                    {
                        "Count": 1,
                        "Host": "10.0.0.14",
                        "Running": 1,
                        "TimeAvg": 3408
                    }
                ],
                "SqlTplStatistics": [
                    {
                        "Count": 1,
                        "Running": 1,
                        "SchemaExample": "postgres",
                        "SqlExample": "DO $$\nDECLARE\n    i INT;\n    nested_json JSONB;\nBEGIN\n    FOR i IN 1..200000 LOOP\n        -- 构造嵌套JSONB（增加解析耗时）\n        nested_json = jsonb_build_object(\n            'profile', jsonb_build_object('level', (i%10)+1, 'active', (i%2=0)),\n            'history', ARRAY[random()*100, random()*200, random()*300]\n        );\n        INSERT INTO slow_log_demo_f396035540ac4d01 (name, age, score, tags, info)\n        VALUES (\n            'User_' || LPAD(i::TEXT, 8, '0'),  -- 8位编号姓名\n            FLOOR(RANDOM()*60)+20,  -- 年龄20-79\n            ROUND((RANDOM()*1000)::NUMERIC, 2),  -- 分数0-1000\n            ARRAY['tag'||(i%10), 'type'||(i%5), 'group'||(i%3)],  -- 3元素数组\n            nested_json\n        );\n        PERFORM pg_sleep(0.2);  -- 每行休眠0.2秒，20万行≈11小时？不，实际循环会分批，这里仅为示例，可调整\n        -- 优化：每1000行休眠1秒（避免总耗时过长），此处演示极端情况\n        IF i % 1000 = 0 THEN\n            PERFORM ",
                        "SqlTpl": "DO $$\nDECLARE\n    i INT;\n    nested_json JSONB;\nBEGIN\n    FOR i IN 1..200000 LOOP\n        -- 构造嵌套JSONB（增加解析耗时）\n        nested_json = jsonb_build_object(\n            'profile', jsonb_build_object('level', (i%10)+1, 'active', (i%2=0)),\n            'history', ARRAY[random()*100, random()*200, random()*300]\n        );\n        INSERT INTO slow_log_demo_f396035540ac4d01 (name, age, score, tags, info)\n        VALUES (\n            'User_' || LPAD(i::TEXT, 8, '0'),  -- 8位编号姓名\n            FLOOR(RANDOM()*60)+20,  -- 年龄20-79\n            ROUND((RANDOM()*1000)::NUMERIC, 2),  -- 分数0-1000\n            ARRAY['tag'||(i%10), 'type'||(i%5), 'group'||(i%3)],  -- 3元素数组\n            nested_json\n        );\n        PERFORM pg_sleep(0.2);  -- 每行休眠0.2秒，20万行≈11小时？不，实际循环会分批，这里仅为示例，可调整\n        -- 优化：每1000行休眠1秒（避免总耗时过长），此处演示极端情况\n        IF i % 1000 = 0 THEN\n            PERFORM ",
                        "TimeAvg": 3408,
                        "TimeMax": 3408,
                        "TimeSum": 3408
                    }
                ],
                "UserStatistics": [
                    {
                        "Count": 1,
                        "Running": 1,
                        "TimeAvg": 3408,
                        "User": "admin"
                    }
                ]
            }
        },
        "RequestId": "3849d5e2-5f9a-46db-bbb9-a0050d6b5498"
    }
}
```

