# Tools

本目录保存项目开发工具的实现文件。正式入口由 Gradle task 提供，本目录不提供独立执行入口。

## 目录

- `checks/`：项目 Java 静态规则检查器、规则实现和规则 fixture。
- `formatter/`：文本、换行、缩进等 Python 格式化脚本。

## checks 实现

### 目录职责

- `project/`：项目源码规则运行域，包含 Gradle 调用入口、规则 runner、规则输入和规则结果。
- `project/rules/`：项目源码规则实现；规则实现 `ProjectRule`，由 `ProjectRules` 注册并由项目源码规则入口执行。
- `project/fixture/`：项目源码规则 fixture 运行域，包含 fixture 用例模型、运行结果和 fixture runner。
- `project/model/`：项目源码规则共享的数据模型。
- `project/analysis/`：项目源码规则共享的源码语义分析和索引。
- `project/support/`：项目源码规则共享的无状态读取、解析、输出和 AST 辅助函数。
- `integrity/`：检查器自身完整性运行域，包含 Gradle 调用入口、规则 runner 和规则输入模型。
- `integrity/rules/`：检查器自身完整性规则实现和注册表；规则实现 `IntegrityRule`，由 `IntegrityRules` 注册并由检查器自检入口执行。
- `integrity/model/`：检查器自身完整性规则共享的数据模型。
- `integrity/support/`：检查器自身完整性规则共享的无状态读取和输出辅助函数。
- `fixtures/`：项目静态规则的正反例；每个 fixture 通过 `expected-rules.txt` 声明预期命中的规则，ok fixture 必须用 `# covers:` 声明覆盖的规则。

### 项目源码规则

模板的 `ProjectRules.all()` 默认返回空列表。`projectRulesCheck` 仍解析正式源码并报告解析错误。

1. 在 `checks/src/checks/project/rules/` 下实现 `ProjectRule`，实现类名以 `Rule` 结尾，使用 `public static final String NAME` 声明规则名。
2. 在 `ProjectRules.all()` 中直接实例化并注册规则，在本节逐行登记规则文件名和职责。文件名用行内代码标记，省略目录。
3. 在 `checks/fixtures/` 为每个正反例建立子目录。每个目录直接放置 Java 样例和 `expected-rules.txt`，违规样例列出预期规则名，合规样例用 `# covers: RuleName` 声明覆盖范围。
4. 运行 `projectRulesFixtureCheck` 核对样例结果，运行 `projectRulesIntegrityCheck` 核对注册、覆盖与文档。自检规则由 `IntegrityRules.all()` 注册。

### 自检规则

- `RuleRegistrySyncRule.java`：检查项目源码规则文件和 `ProjectRules.all()` 注册表同步。
- `FixtureIntegrityRule.java`：检查 fixture 目录形状、违规样例覆盖和 ok 样例覆盖。
- `ReadmeRuleListSyncRule.java`：检查 README 中的项目源码规则列表同步。

## formatter 实现

根目录 `tools/` 内的文本只参与编码和换行检查与修复。源码树中的同名目录照常参与 Java 格式检查与修复。

- `common.py` 通过 Git 枚举已跟踪和未忽略的新文件，按 `.gitattributes` 统一判断文本类型与换行符。`-text` 文件跳过，`text` 文件按文本处理，`text=auto` 或未指定时跳过含 NUL 字节的文件。
- `utf8_no_bom.py` 校验完整文本的 UTF-8 编码。非法字节按相对路径和字节偏移报告，文件保持原样。修复时仅移除合法文本开头的 BOM。
- `format_lines.py` 默认使用 `auto`，逐文件读取 `eol`，未指定时使用 LF。`--line-ending lf` 或 `--line-ending crlf` 可强制指定，`--check` 只检查。
- `java_tabs.py` 将 Java 行首四空格缩进转换为 tab 缩进，保留原换行符。
- `java_single_final_blank_line.py` 按 `.gitattributes` 保留一个文件末尾换行符，移除额外空行。
- `remove_pycache.py` 删除项目中的 `__pycache__` 目录。

## Gradle 任务

- `checkFormatterGit`：检查 Git 命令和当前工作树，格式检查与修复任务自动执行。
- `formatProject`：执行 formatter 并写入修复。
- `verifyFormat`：执行 formatter 检查模式，不写入文件。
- `projectRulesCheck`：执行项目 Java 静态规则。
- `projectRulesFixtureCheck`：执行项目静态规则 fixture。
- `projectRulesIntegrityCheck`：聚合执行检查器自身完整性检查。
- `fixProject`：修复格式、编译 Java 并执行项目配置的验证任务。
- `verifyProject`：检查格式、编译 Java 并执行项目配置的验证任务。
- `distZip`：打包模组清单、运行 jar 和发布资源，输出至 `dist/`。
