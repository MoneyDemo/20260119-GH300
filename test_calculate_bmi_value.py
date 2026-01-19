"""
calculate_bmi_value 函數的單元測試
測試 BMI 值計算的正確性
"""

import pytest
from app import calculate_bmi_value


def test_normal_bmi_calculation():
    """測試正常 BMI 值的計算"""
    # Arrange: 準備測試資料 - 體重 70kg, 身高 67 英吋
    weight_kg = 70
    height_in = 67
    expected_bmi = 24.17  # 預期的 BMI 值
    
    # Act: 執行要測試的函數
    actual_bmi = calculate_bmi_value(weight_kg, height_in)
    
    # Assert: 驗證結果是否符合預期（允許小數點後兩位的誤差）
    assert round(actual_bmi, 2) == expected_bmi

def test_underweight_bmi_calculation():
    """測試體重過輕情況的 BMI 值計算"""
    # Arrange: 準備測試資料 - 體重 50kg, 身高 70 英吋
    weight_kg = 50
    height_in = 70
    expected_bmi = 15.82  # 預期的 BMI 值
    
    # Act: 執行要測試的函數
    actual_bmi = calculate_bmi_value(weight_kg, height_in)
    
    # Assert: 驗證結果是否符合預期（允許小數點後兩位的誤差）
    assert round(actual_bmi, 2) == expected_bmi

def test_overweight_bmi_calculation():
    """測試過重情況的 BMI 值計算"""
    # Arrange: 準備測試資料 - 體重 85kg, 身高 65 英吋
    weight_kg = 85
    height_in = 65
    expected_bmi = 31.18  # 預期的 BMI 值
    
    # Act: 執行要測試的函數
    actual_bmi = calculate_bmi_value(weight_kg, height_in)
    
    # Assert: 驗證結果是否符合預期（允許小數點後兩位的誤差）
    assert round(actual_bmi, 2) == expected_bmi

def test_height_conversion_accuracy():
    """測試英吋轉換為公尺的精確度"""
    # Arrange: 準備測試資料 - 體重 60kg, 身高 60 英吋（剛好 1.524 公尺）
    weight_kg = 60
    height_in = 60
    # 計算預期值：60 英吋 = 1.524 公尺, BMI = 60 / (1.524^2) = 25.83
    expected_bmi = 25.83
    
    # Act: 執行要測試的函數
    actual_bmi = calculate_bmi_value(weight_kg, height_in)
    
    # Assert: 驗證結果是否符合預期（允許小數點後兩位的誤差）
    assert round(actual_bmi, 2) == expected_bmi

def test_low_weight_low_height():
    """測試低體重低身高的邊界情況"""
    # Arrange: 準備測試資料 - 體重 45kg, 身高 60 英吋
    weight_kg = 45
    height_in = 60
    expected_bmi = 19.38  # 預期的 BMI 值
    
    # Act: 執行要測試的函數
    actual_bmi = calculate_bmi_value(weight_kg, height_in)
    
    # Assert: 驗證結果是否符合預期（允許小數點後兩位的誤差）
    assert round(actual_bmi, 2) == expected_bmi

def test_high_weight_high_height():
    """測試高體重高身高的邊界情況"""
    # Arrange: 準備測試資料 - 體重 100kg, 身高 75 英吋
    weight_kg = 100
    height_in = 75
    expected_bmi = 27.56  # 預期的 BMI 值
    
    # Act: 執行要測試的函數
    actual_bmi = calculate_bmi_value(weight_kg, height_in)
    
    # Assert: 驗證結果是否符合預期（允許小數點後兩位的誤差）
    assert round(actual_bmi, 2) == expected_bmi

def test_decimal_weight_and_height():
    """測試小數體重和身高的計算"""
    # Arrange: 準備測試資料 - 體重 72.5kg, 身高 68.5 英吋
    weight_kg = 72.5
    height_in = 68.5
    # 68.5 英吋 = 1.7399 公尺, BMI = 72.5 / (1.7399^2) = 23.95
    expected_bmi = 23.95
    
    # Act: 執行要測試的函數
    actual_bmi = calculate_bmi_value(weight_kg, height_in)
    
    # Assert: 驗證結果是否符合預期（允許小數點後兩位的誤差）
    assert round(actual_bmi, 2) == expected_bmi

def test_bmi_returns_positive_value():
    """測試 BMI 值必為正數"""
    # Arrange: 準備測試資料 - 體重 65kg, 身高 66 英吋
    weight_kg = 65
    height_in = 66
    
    # Act: 執行要測試的函數
    actual_bmi = calculate_bmi_value(weight_kg, height_in)
    
    # Assert: 驗證 BMI 值必為正數
    assert actual_bmi > 0

def test_bmi_calculation_with_very_tall_person():
    """測試極高身高的 BMI 計算"""
    # Arrange: 準備測試資料 - 體重 90kg, 身高 80 英吋（非常高）
    weight_kg = 90
    height_in = 80
    expected_bmi = 21.80  # 預期的 BMI 值
    
    # Act: 執行要測試的函數
    actual_bmi = calculate_bmi_value(weight_kg, height_in)
    
    # Assert: 驗證結果是否符合預期（允許小數點後兩位的誤差）
    assert round(actual_bmi, 2) == expected_bmi

def test_bmi_calculation_with_very_short_person():
    """測試極低身高的 BMI 計算"""
    # Arrange: 準備測試資料 - 體重 55kg, 身高 58 英吋（偏矮）
    weight_kg = 55
    height_in = 58
    expected_bmi = 25.34  # 預期的 BMI 值
    
    # Act: 執行要測試的函數
    actual_bmi = calculate_bmi_value(weight_kg, height_in)
    
    # Assert: 驗證結果是否符合預期（允許小數點後兩位的誤差）
    assert round(actual_bmi, 2) == expected_bmi


# ==================== 邊界值測試 ====================

def test_bmi_with_minimum_valid_weight():
    """測試最小有效體重（接近零的正數）"""
    # Arrange: 準備測試資料 - 極小體重 0.1kg, 身高 60 英吋
    weight_kg = 0.1
    height_in = 60
    expected_bmi = 0.04  # 預期的 BMI 值
    
    # Act: 執行要測試的函數
    actual_bmi = calculate_bmi_value(weight_kg, height_in)
    
    # Assert: 驗證結果是否符合預期（允許小數點後兩位的誤差）
    assert round(actual_bmi, 2) == expected_bmi


def test_bmi_with_minimum_valid_height():
    """測試最小有效身高（接近零的正數）"""
    # Arrange: 準備測試資料 - 體重 50kg, 極小身高 1 英吋
    weight_kg = 50
    height_in = 1
    expected_bmi = 77500.16  # 預期的 BMI 值（極高）
    
    # Act: 執行要測試的函數
    actual_bmi = calculate_bmi_value(weight_kg, height_in)
    
    # Assert: 驗證結果是否符合預期（允許小數點後兩位的誤差）
    assert round(actual_bmi, 2) == expected_bmi


def test_bmi_with_very_small_decimal_values():
    """測試極小的小數值"""
    # Arrange: 準備測試資料 - 體重 0.5kg, 身高 10 英吋
    weight_kg = 0.5
    height_in = 10
    expected_bmi = 7.75  # 預期的 BMI 值
    
    # Act: 執行要測試的函數
    actual_bmi = calculate_bmi_value(weight_kg, height_in)
    
    # Assert: 驗證結果是否符合預期（允許小數點後兩位的誤差）
    assert round(actual_bmi, 2) == expected_bmi


def test_bmi_with_maximum_realistic_weight():
    """測試最大現實體重"""
    # Arrange: 準備測試資料 - 極重體重 500kg, 身高 70 英吋
    weight_kg = 500
    height_in = 70
    expected_bmi = 158.16  # 預期的 BMI 值
    
    # Act: 執行要測試的函數
    actual_bmi = calculate_bmi_value(weight_kg, height_in)
    
    # Assert: 驗證結果是否符合預期（允許小數點後兩位的誤差）
    assert round(actual_bmi, 2) == expected_bmi


def test_bmi_with_maximum_realistic_height():
    """測試最大現實身高"""
    # Arrange: 準備測試資料 - 體重 100kg, 極高身高 100 英吋
    weight_kg = 100
    height_in = 100
    expected_bmi = 15.50  # 預期的 BMI 值
    
    # Act: 執行要測試的函數
    actual_bmi = calculate_bmi_value(weight_kg, height_in)
    
    # Assert: 驗證結果是否符合預期（允許小數點後兩位的誤差）
    assert round(actual_bmi, 2) == expected_bmi


# ==================== 極端邏輯測試 ====================

def test_bmi_extremely_low_value():
    """測試極低 BMI 值（輕體重配高身高）"""
    # Arrange: 準備測試資料 - 極輕體重 30kg, 極高身高 90 英吋
    weight_kg = 30
    height_in = 90
    expected_bmi = 5.74  # 預期的極低 BMI 值
    
    # Act: 執行要測試的函數
    actual_bmi = calculate_bmi_value(weight_kg, height_in)
    
    # Assert: 驗證結果是否符合預期（允許小數點後兩位的誤差）
    assert round(actual_bmi, 2) == expected_bmi


def test_bmi_extremely_high_value():
    """測試極高 BMI 值（重體重配矮身高）"""
    # Arrange: 準備測試資料 - 極重體重 200kg, 矮身高 55 英吋
    weight_kg = 200
    height_in = 55
    expected_bmi = 102.48  # 預期的極高 BMI 值
    
    # Act: 執行要測試的函數
    actual_bmi = calculate_bmi_value(weight_kg, height_in)
    
    # Assert: 驗證結果是否符合預期（允許小數點後兩位的誤差）
    assert round(actual_bmi, 2) == expected_bmi


def test_bmi_with_equal_weight_and_height_numeric():
    """測試體重和身高數值相等的情況"""
    # Arrange: 準備測試資料 - 體重 60kg, 身高 60 英吋（數值相等）
    weight_kg = 60
    height_in = 60
    expected_bmi = 25.83  # 預期的 BMI 值
    
    # Act: 執行要測試的函數
    actual_bmi = calculate_bmi_value(weight_kg, height_in)
    
    # Assert: 驗證結果是否符合預期（允許小數點後兩位的誤差）
    assert round(actual_bmi, 2) == expected_bmi


def test_bmi_with_very_precise_decimals():
    """測試非常精確的小數值"""
    # Arrange: 準備測試資料 - 精確小數 67.89kg, 68.123 英吋
    weight_kg = 67.89
    height_in = 68.123
    expected_bmi = 22.68  # 預期的 BMI 值
    
    # Act: 執行要測試的函數
    actual_bmi = calculate_bmi_value(weight_kg, height_in)
    
    # Assert: 驗證結果是否符合預期（允許小數點後兩位的誤差）
    assert round(actual_bmi, 2) == expected_bmi


def test_bmi_with_weight_1kg():
    """測試體重剛好 1kg 的邊界情況"""
    # Arrange: 準備測試資料 - 體重 1kg, 身高 60 英吋
    weight_kg = 1
    height_in = 60
    expected_bmi = 0.43  # 預期的 BMI 值
    
    # Act: 執行要測試的函數
    actual_bmi = calculate_bmi_value(weight_kg, height_in)
    
    # Assert: 驗證結果是否符合預期（允許小數點後兩位的誤差）
    assert round(actual_bmi, 2) == expected_bmi


def test_bmi_with_height_1_inch():
    """測試身高剛好 1 英吋的邊界情況"""
    # Arrange: 準備測試資料 - 體重 60kg, 身高 1 英吋
    weight_kg = 60
    height_in = 1
    expected_bmi = 93000.19  # 預期的極高 BMI 值
    
    # Act: 執行要測試的函數
    actual_bmi = calculate_bmi_value(weight_kg, height_in)
    
    # Assert: 驗證結果是否符合預期（允許小數點後兩位的誤差）
    assert round(actual_bmi, 2) == expected_bmi


# ==================== 精度測試 ====================

def test_bmi_calculation_precision_three_decimals():
    """測試 BMI 計算的三位小數精度"""
    # Arrange: 準備測試資料 - 體重 70.555kg, 身高 67.777 英吋
    weight_kg = 70.555
    height_in = 67.777
    expected_bmi = 23.81  # 預期的 BMI 值（精確到兩位小數）
    
    # Act: 執行要測試的函數
    actual_bmi = calculate_bmi_value(weight_kg, height_in)
    
    # Assert: 驗證結果是否符合預期（允許小數點後兩位的誤差）
    assert round(actual_bmi, 2) == expected_bmi


def test_bmi_with_very_close_to_boundary():
    """測試非常接近邊界值的情況"""
    # Arrange: 準備測試資料 - 產生 BMI 接近 18.5 的值
    weight_kg = 45.5
    height_in = 63
    expected_bmi = 17.77  # 預期的 BMI 值
    
    # Act: 執行要測試的函數
    actual_bmi = calculate_bmi_value(weight_kg, height_in)
    
    # Assert: 驗證結果是否符合預期（允許小數點後兩位的誤差）
    assert round(actual_bmi, 2) == expected_bmi


def test_bmi_rounding_edge_case_up():
    """測試四捨五入向上的邊界情況"""
    # Arrange: 準備測試資料 - 產生需要向上進位的 BMI
    weight_kg = 70.7
    height_in = 67
    expected_bmi = 24.41  # 預期的 BMI 值（測試進位）
    
    # Act: 執行要測試的函數
    actual_bmi = calculate_bmi_value(weight_kg, height_in)
    
    # Assert: 驗證結果是否符合預期（允許小數點後兩位的誤差）
    assert round(actual_bmi, 2) == expected_bmi


def test_bmi_rounding_edge_case_down():
    """測試四捨五入向下的邊界情況"""
    # Arrange: 準備測試資料 - 產生需要向下捨去的 BMI
    weight_kg = 69.3
    height_in = 67
    expected_bmi = 23.93  # 預期的 BMI 值（測試捨去）
    
    # Act: 執行要測試的函數
    actual_bmi = calculate_bmi_value(weight_kg, height_in)
    
    # Assert: 驗證結果是否符合預期（允許小數點後兩位的誤差）
    assert round(actual_bmi, 2) == expected_bmi


# ==================== 特殊數值組合測試 ====================

def test_bmi_with_round_numbers():
    """測試整數輸入"""
    # Arrange: 準備測試資料 - 整數體重 80kg, 整數身高 70 英吋
    weight_kg = 80
    height_in = 70
    expected_bmi = 25.31  # 預期的 BMI 值
    
    # Act: 執行要測試的函數
    actual_bmi = calculate_bmi_value(weight_kg, height_in)
    
    # Assert: 驗證結果是否符合預期（允許小數點後兩位的誤差）
    assert round(actual_bmi, 2) == expected_bmi


def test_bmi_with_fractional_weight_integer_height():
    """測試小數體重配整數身高"""
    # Arrange: 準備測試資料 - 小數體重 75.5kg, 整數身高 68 英吋
    weight_kg = 75.5
    height_in = 68
    expected_bmi = 25.31  # 預期的 BMI 值
    
    # Act: 執行要測試的函數
    actual_bmi = calculate_bmi_value(weight_kg, height_in)
    
    # Assert: 驗證結果是否符合預期（允許小數點後兩位的誤差）
    assert round(actual_bmi, 2) == expected_bmi


def test_bmi_with_integer_weight_fractional_height():
    """測試整數體重配小數身高"""
    # Arrange: 準備測試資料 - 整數體重 75kg, 小數身高 68.5 英吋
    weight_kg = 75
    height_in = 68.5
    expected_bmi = 24.77  # 預期的 BMI 值
    
    # Act: 執行要測試的函數
    actual_bmi = calculate_bmi_value(weight_kg, height_in)
    
    # Assert: 驗證結果是否符合預期（允許小數點後兩位的誤差）
    assert round(actual_bmi, 2) == expected_bmi


def test_bmi_calculation_consistency():
    """測試相同輸入產生相同輸出（一致性）"""
    # Arrange: 準備測試資料 - 體重 65kg, 身高 66 英吋
    weight_kg = 65
    height_in = 66
    
    # Act: 執行要測試的函數兩次
    actual_bmi_1 = calculate_bmi_value(weight_kg, height_in)
    actual_bmi_2 = calculate_bmi_value(weight_kg, height_in)
    
    # Assert: 驗證兩次結果完全相同
    assert actual_bmi_1 == actual_bmi_2
