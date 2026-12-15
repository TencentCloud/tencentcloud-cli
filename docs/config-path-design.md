# TCCLI 配置目录跨平台设计

版本：1.0  
日期：2026-12-15  
状态：已实现，待合并到 PR https://github.com/TencentCloud/tencentcloud-cli/pull/145

## 需求

用户要求配置目录按操作系统采用标准位置：Linux 遵循 XDG，Windows 使用 APPDATA，macOS 使用系统原生目录；保留显式覆盖变量；旧 `~/.tccli` 配置需要迁移；不允许继续使用“旧目录存在就切换过去”的判断。

## 调研结论

| 范围 | 标准做法 | 参考 |
| --- | --- | --- |
| XDG 基准目录 | `XDG_CONFIG_HOME` 未设置或为空时用 `$HOME/.config`；相对路径无效，应当忽略 | XDG Base Directory Specification 0.8，https://specifications.freedesktop.org/basedir/latest/ |
| Windows 用户配置 | 使用 Roaming APPDATA，即 `%APPDATA%`；缓存和日志使用 Local APPDATA | Microsoft FOLDERID_RoamingAppData、CSIDL_APPDATA、SpecialFolder.ApplicationData |
| macOS 用户配置 | 使用 `~/Library/Application Support/<应用名>` | Apple 文件系统编程指南对应用支持文件的约定 |
| Go 命令行工具 | go-gh 优先级为 `GH_CONFIG_DIR` → `XDG_CONFIG_HOME/gh` → Windows `AppData/GitHub CLI` → `~/.config/gh` | go-gh `pkg/config/config.go` 的 `ConfigDir()` |
| 全平台 XDG 工具 | opencode 在所有平台使用 `XDG_CONFIG_HOME` 或 `$HOME/.config`，Windows 不使用 APPDATA | anomalyco/opencode `packages/util/src/global-roots.ts` |
| Python 路径库 | platformdirs 在 Windows 默认返回 LOCALAPPDATA，只有显式 roaming 才返回 APPDATA；新版要求 Python 3.11 | platformdirs 文档 |

## 最终方案

`get_tccli_home()` 的优先级如下：

1. `TCCLI_CONFIG_HOME`：显式覆盖，最高优先级。相对路径按原样保留，以兼容现有行为；以 `~` 开头的路径展开用户主目录。
2. Windows：`%APPDATA%\tccli`。`APPDATA` 未设置或不是绝对路径时，退到 `$HOME/.config/tccli`。
3. macOS：`~/Library/Application Support/tccli`。
4. Linux 和其他系统：绝对路径的 `$XDG_CONFIG_HOME/tccli`，否则 `~/.config/tccli`。

旧目录 `~/.tccli` 不再参与路径选择。新增 `migrate_legacy_config()` 以复制方式迁移文件和子目录，不覆盖目标端已有文件，不删除源文件。命令行入口是 `tccli configure migrate-legacy`。

还必须跟随新目录的调用点包括 `tccli/credentials.py`、`tccli/oauth.py`、`tccli/sso.py` 中的凭证文件，以及 `tccli/log.py` 中的日志目录。原先约 265 个自动生成服务客户端已经调用 `get_tccli_home()`。

## 兼容性

- 代码保持 Python 2.7 语法兼容，不使用 f-string 和 pathlib。
- `TCCLI_CONFIG_HOME` 兼容已有的绝对路径用法。
- 旧配置不会自动生效，需要显式执行迁移命令。
- `tox.ini` 的测试环境是 `py27,py38,pep8`。当前机器只有 Python 3.12，已经运行 pytest 与 pycodestyle，Python 2.7 环境尚未实跑。

## 测试

新增 `tests/test_config_path.py`，覆盖显式覆盖、Windows APPDATA、Windows 缺 APPDATA、macOS 系统目录、Linux XDG 绝对路径、Linux XDG 相对路径、Linux 缺省目录、旧目录存在时不改变新路径、迁移复制、迁移跳过、迁移同路径报错、迁移源目录不存在。测试使用 `mock.patch.dict(os.environ, clear=True)` 和 `mock.patch` 隔离环境变量与平台，不写真实主目录。

修改 `tests/test_action_caller.py` 与 `tests/test_request_client.py`，把配置目录显式指向测试临时目录，避免旧测试里“任意路径都替换成 tmpdir”的 `expanduser` mock 影响新路径函数。

Python 3.12 下结果：

- `pytest tests -q --tb=no`：8 failed、357 passed、3 skipped。基线 f979f2e2 是 30 failed、324 passed、3 skipped；剩余 8 个失败全部在基线失败名单内。
- `pytest tccli/plugins/cos/tests -q --tb=no`：5 failed、287 passed，与基线完全一致。
- `pycodestyle` 检查本次改动文件通过。
