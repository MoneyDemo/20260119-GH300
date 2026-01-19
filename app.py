import math

# write a bmi console application, user will input weight in kg and height in inches, then the application will calculate and display the BMI value along with the BMI category. all code should be in a single function named calculate_bmi.

def get_user_input():
    """取得使用者輸入的體重和身高"""
    while True:
        try:
            weight_kg = float(input("Enter your weight in kilograms: "))
            if weight_kg <= 0 or weight_kg > 500:  # 合理範圍驗證
                print("體重必須在 0 到 500 公斤之間，請重新輸入。")
                continue
            
            height_in = float(input("Enter your height in inches: "))
            if height_in <= 0 or height_in > 100:  # 合理範圍驗證
                print("身高必須在 0 到 100 英吋之間，請重新輸入。")
                continue
            
            return weight_kg, height_in
        except ValueError:
            print("輸入格式錯誤，請輸入有效的數字。")
        except KeyboardInterrupt:
            print("\n程式已取消。")
            exit(0)

def calculate_bmi_value(weight_kg, height_in):
    """計算 BMI 值"""
    try:
        # Convert inches to meters (1 inch = 0.0254 meters)
        height_m = height_in * 0.0254
        bmi = weight_kg / (height_m ** 2)
        
        # 檢查結果是否為有效數字
        if math.isnan(bmi) or math.isinf(bmi):
            raise ValueError("BMI 計算結果無效")
        
        return round(bmi, 2)  # 限制精度
    except Exception as e:
        raise ValueError(f"BMI 計算失敗: {str(e)}")

def get_bmi_category(bmi):
    """根據 BMI 值判斷分類"""
    if bmi < 18.5:
        return "體重過輕"
    elif 18.5 <= bmi < 24:
        return "正常範圍"
    elif 24 <= bmi < 27:
        return "過重"
    elif 27 <= bmi < 30:
        return "輕度肥胖"
    elif 30 <= bmi < 35:
        return "中度肥胖"
    else:
        return "重度肥胖"

def display_result(bmi, category):
    """顯示 BMI 計算結果"""
    print(f"Your BMI is: {bmi:.2f}")
    print(f"Your BMI category is: {category}")

def calculate_bmi():
    """主要協調函數，整合所有步驟"""
    # 1. 取得使用者輸入
    weight_kg, height_in = get_user_input()
    
    # 2. 計算 BMI
    bmi = calculate_bmi_value(weight_kg, height_in)
    
    # 3. 判斷 BMI 分類
    category = get_bmi_category(bmi)
    
    # 4. 顯示結果
    display_result(bmi, category)

# Call the function to execute the BMI calculation
if __name__ == "__main__":
    calculate_bmi()