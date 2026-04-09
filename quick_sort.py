def quick_sort(arr):
    """
    快速排序算法
    平均时间复杂度: O(n log n)
    最坏时间复杂度: O(n^2)
    空间复杂度: O(log n)（递归栈）
    """
    # 如果数组长度小于等于1，直接返回（已经是排序好的）
    if len(arr) <= 1:
        return arr

    # 使用副本进行原地排序，避免修改传入参数
    result = arr.copy()
    _quick_sort_inplace(result, 0, len(result) - 1)
    return result


def _quick_sort_inplace(arr, low, high):
    """
    对数组指定区间进行原地快速排序
    """
    if low < high:
        # 分区并拿到基准元素的最终位置
        pivot_index = _partition(arr, low, high)

        # 递归处理基准左边和右边
        _quick_sort_inplace(arr, low, pivot_index - 1)
        _quick_sort_inplace(arr, pivot_index + 1, high)


def _partition(arr, low, high):
    """
    以最后一个元素为基准进行分区
    """
    pivot = arr[high]
    i = low - 1

    # 将小于等于基准的元素移动到左边
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    # 将基准元素放到正确位置
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


# 测试代码
if __name__ == "__main__":
    # 测试用例
    test_arrays = [
        [64, 34, 25, 12, 22, 11, 90],
        [3, -1, 0, 5, -2],
        [1],
        [],
        [5, 5, 5, 1],
        [1, 2, 3, 4, 5],  # 已排序
        [5, 4, 3, 2, 1],  # 逆序
    ]

    print("快速排序测试:")
    print("-" * 40)

    for arr in test_arrays:
        original = arr.copy()
        sorted_arr = quick_sort(arr)
        print(f"原始数组: {original}")
        print(f"排序结果: {sorted_arr}")
        print("-" * 40)
