# sort

这个仓库包含两个等价的归并排序示例：`merge_sort.py` 和 `merge_sort2.py`。

## 关键逻辑

- `split_array(arr)` 负责归并排序分治过程中的“分”，按中点把数组划分成左右两部分。
- `merge_sort(arr)` 递归排序左右两部分，再通过 `merge(left, right)` 合并为有序数组。
- 两个脚本都带有内置断言测试，可直接运行验证分割逻辑和排序结果。

## 运行

```bash
python3 merge_sort.py
python3 merge_sort2.py
```
