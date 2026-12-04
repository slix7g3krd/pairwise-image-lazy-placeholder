# pairwise-image-lazy-placeholder

## 领域

应用开发

## 主题

图片懒加载与占位

## 说明

占位按比例预留、加载按可见取消、请求按缓存复用。

## 目录

- `web/__init__.py`
- `web/lazyload.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_lazyload.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
