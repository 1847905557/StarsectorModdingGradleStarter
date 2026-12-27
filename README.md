# Starsector Modding Gradle Starter

用于 Starsector Java 模组的 Gradle 构建模板，包含格式化工具、可扩展的源码检查器和发布任务。

## 初始化

1. 安装 JDK 17、Git 和 Python 3.9 或更高版本。使用仓库自带的 Gradle Wrapper，首次构建需要下载 Gradle 和 JavaParser 依赖。
2. 将项目放在游戏的 `mods/<模组目录>/` 下。使用 ZIP 或直接复制文件时，保留 `.gitattributes` 与 `.gitignore`。如果目录尚未处于 Git 工作树中，在模组根目录执行 `git init`。
3. 在项目根目录执行 `.\gradlew.bat verifyProject`。空模板可直接验证，`src/` 和 `tools/checks/fixtures/` 中的占位文件用于保留目录。
4. 将 Java 源码放入 `src/`。游戏依赖从 `../../starsector-core/` 读取，额外模组依赖按需添加到 `build.gradle` 的 `modJarDirs`。
5. 发布前在项目根目录提供 `mod_info.json`。`id` 用作项目名，`jars` 首项指定主 jar 名称，路径应为 `jars/<文件名>.jar`。`version` 的 `major`、`minor` 和 `patch` 决定发布包版本。

## 常用命令

```powershell
.\gradlew.bat verifyFormat
.\gradlew.bat formatProject
.\gradlew.bat verifyProject
.\gradlew.bat fixProject
.\gradlew.bat distZip
```

- `verifyFormat` 和 `verifyProject` 检查格式并保持源文件原样。`formatProject` 和 `fixProject` 会写入格式修复。
- `verifyProject` 和 `fixProject` 均执行 Java 编译、项目规则检查、样例检查与检查器自检。规则接入与格式化行为见 [工具说明](tools/README.md)。
- Python 命令默认使用 `python`。使用其他解释器时可传入 `-PpythonCommand=python3`。
- `distZip` 构建主 jar 并生成 `dist/<项目名>-<版本>.zip`，同一版本再次打包时更新同名文件。发布内容沿用当前 `mod_info.json`，并收录已有的中英文备用清单、资源、许可和第三方声明。
