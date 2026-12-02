class InputReader:
    def __init__(self):
        self.__file_path: str = "input.txt"
        self.__text: str = self.__read_file()
    
    def __read_file(self) -> str:
        with open(self.__file_path, "r", encoding="utf-8") as file:
            return file.read().strip()

    def get_text(self) -> str:
        return self.__text


class ColorsAnalyzer:
    def __init__(self):
        self.__color_list: tuple[str] = ('r', 'o', 'y', 'g', 'b', 'v')
        self.__color_weights: dict[str, int] = {
            color: index + 1
            for index, color in enumerate(self.__color_list)
        }
        self.__input_reader: InputReader = InputReader()
        self.__program: str = self.__input_reader.get_text()
        self.__rearranged_program: str = self.__rearrange_instructions()
        self.__original_distance: int = self.__calculate_total_distance(self.__program)
        self.__rearranged_distance: int = self.__calculate_total_distance(self.__rearranged_program)

    # def __sort_text_convert(self) -> int:
    #     color_counts: list[int] = [0 for _ in range(6)]
    #     for c in self.__program:
    #         color_counts[self.__color_weights[c] - 1] += 1
    #     distance: int = 5
    #     output: int = color_counts[0] * 6
    #     for i in range(5, 0, -1):
    #         if color_counts[i] == 0:
    #             distance -= 1
    #             continue
    #         output += distance
    #         output += ((color_counts[i] - 1) * 6)
    #         distance = 5
    #     return output

    def __rearrange_instructions(self) -> str:
        color_counts: list[int] = [0] * 6
        for c in self.__program:
            color_counts[self.__color_weights[c] - 1] += 1
        parts: list[str] = [self.__color_list[0] * color_counts[0]]
        for i in range(5, 0, -1):
            parts.append(self.__color_list[i] * color_counts[i])
        return ''.join(parts)

    def __calculate_total_distance(self, text: str) -> int:
        current_color: str = 'r'
        total_distance: int = 0
        for c in text:
            distance: int = (self.__color_weights[c] - self.__color_weights[current_color]) % 6
            if distance == 0:
                distance = 6
            total_distance += distance
            current_color = c
        return total_distance

    def get_original_distance(self):
        return self.__original_distance

    def get_rearranged_distance(self):
        return self.__rearranged_distance


if __name__ == "__main__":
    colorsAnalyzer: ColorsAnalyzer = ColorsAnalyzer()
    q1: int = colorsAnalyzer.get_original_distance()
    q2: int = colorsAnalyzer.get_rearranged_distance()
    print(f'{q1 = }, {q2 = }')
