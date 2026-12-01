class Ids:
    def __init__(self):
        self.__file_path: str = "input.txt"
        self.__ids: list[int] = self.__read_file()
    
    def __read_file(self) -> list[int]:
        with open(self.__file_path, "r", encoding="utf-8") as file:
            return [int(line) for line in file if line.strip()]

    def get_ids(self) -> list[int]:
        return self.__ids.copy()


class IdsAnalyzer:
    def __init__(self):
        self.__items_to_collect: int = 3
        self.__ids: Ids = Ids()
        self.__id_count, self.__max_appear = self.__count_id()
        self.__frequency_buckets: list[list[int]] = self.__build_frequency_buckets()
        self.__common_ids: list[int] = self.__find_ids(least_common=False)
        self.__multiple_common_ids: int = self.__multiply(self.__common_ids)
        self.__least_common_ids: list[int] = self.__find_ids(least_common=True)
        self.__multiple_least_common_ids: int = self.__multiply(self.__least_common_ids)

    def __count_id(self) -> tuple[dict[int, int], int]:
        counters: dict[int, int] = {}
        max_appear: int = 0
        for item_id in self.__ids.get_ids():
            val: int = counters.get(item_id, 0) + 1
            counters[item_id] = val
            if val > max_appear:
                max_appear = val
        return (counters, max_appear)

    def __build_frequency_buckets(self) -> list[list[int]]:
        bucket_count: int = self.__max_appear + 1
        buckets: list[list[int]] = [[] for _ in range(bucket_count)]
        for item_id, frequency in self.__id_count.items():
            buckets[frequency].append(item_id)
        return buckets
    
    def __find_ids(self, least_common: bool) -> list[int]:
        common_ids: list[int] = []
        iterate_range: range = (
            range(1, self.__max_appear + 1)
            if least_common
            else range(self.__max_appear, 0, -1)
        )
        for i in iterate_range:
            for item_id in self.__frequency_buckets[i]:
                common_ids.append(item_id)
                if len(common_ids) == self.__items_to_collect:
                    return common_ids
        return common_ids

    def __multiply(self, ids_list: list[int]) -> int:
        mul: int = 1
        for item_id in ids_list:
            mul *= item_id
        return mul

    def get_multiple_common_ids(self) -> int:
        return self.__multiple_common_ids

    def get_multiple_least_common_ids(self) -> int:
        return self.__multiple_least_common_ids


if __name__ == "__main__":
    idsAnalyzer: IdsAnalyzer = IdsAnalyzer()
    q1: int = idsAnalyzer.get_multiple_common_ids()
    q2: int = idsAnalyzer.get_multiple_least_common_ids()
    print(f'{q1 = }, {q2 = }')
