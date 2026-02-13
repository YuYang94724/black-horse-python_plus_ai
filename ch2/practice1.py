# 定義一個方法: 根據傳入的底和高計算三角形面積 (底 * 高 / 2)
import sys


def triangle_area(b, h):
    """
    根據傳入的底和高計算三角形面積

    :param b: 底長
    :param h: 高
    :return: 三角形面積
    """
    return b * h / 2

print("底 5 高 5的面積", triangle_area(5, 5))

# 定義一個方法: 計算傳入的字串中母音字母的個數 (a、e、i、o、u)
def count_aeiou(s):
    """
    計算字串中的母音字母個數
    :param s: 計算的字串
    :return: 母音數量
    """
    count = 0
    for c in s:
        if c.lower() in 'aeiou':
            count += 1
    return count

print(count_aeiou("hello world"))

# 定義一個方法: 計算傳入的班級學生考試成績最高分、最低分、平均分(保留point後第一位) 並return
def calculate_score(source_list):
    """
    計算傳入的班級學生考試成績最高分、最低分、平均分(保留point後第一位)
    :param source_list: 分數列表
    :return: 最高分, 最低分, 平均分
    """
    max_score = max(source_list)
    min_score = min(source_list)
    average_score = round(sum(source_list) / len(source_list), 1)
    return max_score, min_score, average_score

score_list = [589, 609, 605, 643, 677, 455, 477, 489, 503]

max_s, min_s, average_s = calculate_score(score_list)
print(f"最高分 ${max_s}")
print(f"最低分 ${min_s}")
print(f"平均分 ${average_s}")