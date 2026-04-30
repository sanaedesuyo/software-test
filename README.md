# Prime Factorization Auto Test (Python + uv)

## 测试脚本主要结构

- `tests/test_prime_factorization_ui.py`
  - `PrimeFactorizationUITest`：测试类，包含一次基础功能检查。
  - `setUp()`：启动 Chrome WebDriver（无头模式）。
  - `tearDown()`：关闭浏览器资源。
  - `_normalize_result()`：将 `×`、`*` 等符号统一成 `x`，便于断言。
  - `test_factorize_100_should_include_2x2x5x5()`：输入 `100` 后点击计算，检查结果包含 `2x2x5x5`。

## 测试脚本主要工作步骤

1. 打开目标页面 `http://www.atoolbox.net/xxx`（示例占位 URL）。
2. 定位输入框、计算按钮和结果区域（示例 ID：`factor-input`、`factor-submit-btn`、`factor-result`）。
3. 在输入框中输入 `100` 并触发计算。
4. 等待结果区域渲染完成，读取输出文本。
5. 标准化结果字符串后，断言其中包含 `2x2x5x5`。

## 使用 uv 管理依赖与运行

```bash
uv sync
uv run python tests/test_prime_factorization_ui.py
```

## 说明

- 页面 URL、元素 ID、按钮与结果区域定位方式均为示例命名，可按真实页面进行替换。
