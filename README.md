# sort

一个最小化的 Python 归并排序示例仓库。

## 文件说明

- `merge_sort.py`：归并排序实现（含“分”逻辑 `split_in_half`）。
- `merge_sort2.py`：与 `merge_sort.py` 一致的第二份实现。

## 运行

```bash
python3 merge_sort.py
python3 merge_sort2.py
```

## “分”逻辑

仓库中新增了可复用的拆分函数：

```python
left, right = split_in_half(arr)
```

用于将输入数组按中点一分为二，供归并排序递归阶段使用。