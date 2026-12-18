# Задание 7
# ======================================================================
# Группировка анаграмм.
# На вход функции поступает список строк, с случайным набором осмысленных слов на английском языке в верхнем и нижнем регистре.
# Функция возвращает список списков строк, представляющих собой сгруппированные анаграммы.
# >> groupAnagrams(["eat", "tea", "tan", "ate, "nat", "bat"])
# >> [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]
#
# >> groupAnagrams(["a"])
# >> [["a"]]

def group_anagrams(words):
    groups = {}
    for w in words:
        key = "".join(sorted(w.lower()))
        if key not in groups:
            groups[key] = []
        groups[key].append(w)

    result = []
    for g in groups.values():
        sorted_group = sorted(g, key=str.lower)
        result.append(sorted_group)
    result.sort(key=len)
    return result


print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])) # [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]
print(group_anagrams(["a"])) # [["a"]]
