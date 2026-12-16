from string import punctuation
def get_word_count() -> int:
    try:
        text = input("请输入一段英文文本：")
        text = text.lower()

        punctuation = ".,!?;:\"'"
        for p in punctuation:
            text = text.replace(p, "")

        words = text.split()
        counts = {}
        for word in words:
            counts[word] = counts.get(word, 0) + 1

        sorted_items = sorted(counts.items(), key=lambda x: x[1], reverse=True)

        print("\n单词统计结果是（按频率降序排序）")
        for word, num in sorted_items:
            print(f"单词{word}出现的次数是：{num}")
    except Exception as e:
        print(f"程序出现了{e}的异常")

if __name__ == "__main__":
    get_word_count()