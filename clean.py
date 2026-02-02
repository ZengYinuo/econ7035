import pandas as pd
import sys

def main():
    # 验证 3 个位置参数
    if len(sys.argv) != 4:
        print("错误：参数错误！用法：python3 clean.py <input1> <input2> <output>")
        sys.exit(1)
    
    input1 = sys.argv[1]
    input2 = sys.argv[2]
    output = sys.argv[3]

    # 步骤1：合并两个文件（内连接，保留共同 ID）
    df_contact = pd.read_csv(input1)
    df_other = pd.read_csv(input2)
    merged_df = pd.merge(
        df_contact,
        df_other,
        left_on="respondent_id",
        right_on="id",
        how="inner"
    )
    merged_df.drop(columns=["id"], inplace=True)  # 删除重复 ID 列

    # 步骤2：删除含缺失值的行
    cleaned_df = merged_df.dropna(how="any")

    # 步骤3：删除 job 含 'insurance' 或 'Insurance' 的行
    cleaned_df = cleaned_df[~cleaned_df["job"].str.contains("insurance", case=False, na=False)]

    # 步骤4：保存清洗后的数据
    cleaned_df.to_csv(output, index=False)

    # Task3 要求：打印输出文件形状（172 行 7 列）
    print(f"✅ 清洗完成！输出文件形状：{cleaned_df.shape}")

if __name__ == "__main__":
    main()
# Task3: 打印输出文件形状
