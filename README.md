# mock-data-generator

前端联调时随手生成 mock 数据，不用再手写假 JSON。

## 用法

```bash
python3 mock.py users 20                 # 20 个用户
python3 mock.py orders 50 --seed 42      # 50 个订单
python3 mock.py users 100 > users.json   # 存成文件
```

同一个 seed 每次生成的数据完全一样，报 bug 时能精确复现。

只用 Python 标准库，不需要安装依赖。
