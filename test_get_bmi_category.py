"""
get_bmi_category 函數的單元測試
測試 BMI 分類判斷的正確性
"""

import pytest
from app import get_bmi_category


def test_underweight_lower_boundary():
    """測試體重過輕的下邊界值"""
    # Arrange: 準備測試資料 - BMI 值為 15.0（遠低於 18.5）
    bmi = 15.0
    expected_category = "體重過輕"
    
    # Act: 執行要測試的函數
    actual_category = get_bmi_category(bmi)
    
    # Assert: 驗證分類結果是否正確
    assert actual_category == expected_category


def test_underweight_upper_boundary():
    """測試體重過輕的上邊界值"""
    # Arrange: 準備測試資料 - BMI 值為 18.4（接近但小於 18.5）
    bmi = 18.4
    expected_category = "體重過輕"
    
    # Act: 執行要測試的函數
    actual_category = get_bmi_category(bmi)
    
    # Assert: 驗證分類結果是否正確
    assert actual_category == expected_category


def test_normal_lower_boundary():
    """測試正常範圍的下邊界值"""
    # Arrange: 準備測試資料 - BMI 值為 18.5（正常範圍的最低值）
    bmi = 18.5
    expected_category = "正常範圍"
    
    # Act: 執行要測試的函數
    actual_category = get_bmi_category(bmi)
    
    # Assert: 驗證分類結果是否正確
    assert actual_category == expected_category


def test_normal_middle_value():
    """測試正常範圍的中間值"""
    # Arrange: 準備測試資料 - BMI 值為 21.0（正常範圍的中間值）
    bmi = 21.0
    expected_category = "正常範圍"
    
    # Act: 執行要測試的函數
    actual_category = get_bmi_category(bmi)
    
    # Assert: 驗證分類結果是否正確
    assert actual_category == expected_category


def test_normal_upper_boundary():
    """測試正常範圍的上邊界值"""
    # Arrange: 準備測試資料 - BMI 值為 23.9（接近但小於 24）
    bmi = 23.9
    expected_category = "正常範圍"
    
    # Act: 執行要測試的函數
    actual_category = get_bmi_category(bmi)
    
    # Assert: 驗證分類結果是否正確
    assert actual_category == expected_category


def test_overweight_lower_boundary():
    """測試過重的下邊界值"""
    # Arrange: 準備測試資料 - BMI 值為 24.0（過重的最低值）
    bmi = 24.0
    expected_category = "過重"
    
    # Act: 執行要測試的函數
    actual_category = get_bmi_category(bmi)
    
    # Assert: 驗證分類結果是否正確
    assert actual_category == expected_category


def test_overweight_upper_boundary():
    """測試過重的上邊界值"""
    # Arrange: 準備測試資料 - BMI 值為 26.9（接近但小於 27）
    bmi = 26.9
    expected_category = "過重"
    
    # Act: 執行要測試的函數
    actual_category = get_bmi_category(bmi)
    
    # Assert: 驗證分類結果是否正確
    assert actual_category == expected_category


def test_mild_obesity_lower_boundary():
    """測試輕度肥胖的下邊界值"""
    # Arrange: 準備測試資料 - BMI 值為 27.0（輕度肥胖的最低值）
    bmi = 27.0
    expected_category = "輕度肥胖"
    
    # Act: 執行要測試的函數
    actual_category = get_bmi_category(bmi)
    
    # Assert: 驗證分類結果是否正確
    assert actual_category == expected_category


def test_mild_obesity_upper_boundary():
    """測試輕度肥胖的上邊界值"""
    # Arrange: 準備測試資料 - BMI 值為 29.9（接近但小於 30）
    bmi = 29.9
    expected_category = "輕度肥胖"
    
    # Act: 執行要測試的函數
    actual_category = get_bmi_category(bmi)
    
    # Assert: 驗證分類結果是否正確
    assert actual_category == expected_category


def test_moderate_obesity_lower_boundary():
    """測試中度肥胖的下邊界值"""
    # Arrange: 準備測試資料 - BMI 值為 30.0（中度肥胖的最低值）
    bmi = 30.0
    expected_category = "中度肥胖"
    
    # Act: 執行要測試的函數
    actual_category = get_bmi_category(bmi)
    
    # Assert: 驗證分類結果是否正確
    assert actual_category == expected_category


def test_moderate_obesity_upper_boundary():
    """測試中度肥胖的上邊界值"""
    # Arrange: 準備測試資料 - BMI 值為 34.9（接近但小於 35）
    bmi = 34.9
    expected_category = "中度肥胖"
    
    # Act: 執行要測試的函數
    actual_category = get_bmi_category(bmi)
    
    # Assert: 驗證分類結果是否正確
    assert actual_category == expected_category


def test_severe_obesity_lower_boundary():
    """測試重度肥胖的下邊界值"""
    # Arrange: 準備測試資料 - BMI 值為 35.0（重度肥胖的最低值）
    bmi = 35.0
    expected_category = "重度肥胖"
    
    # Act: 執行要測試的函數
    actual_category = get_bmi_category(bmi)
    
    # Assert: 驗證分類結果是否正確
    assert actual_category == expected_category


def test_severe_obesity_high_value():
    """測試重度肥胖的高值情況"""
    # Arrange: 準備測試資料 - BMI 值為 40.0（重度肥胖的高值）
    bmi = 40.0
    expected_category = "重度肥胖"
    
    # Act: 執行要測試的函數
    actual_category = get_bmi_category(bmi)
    
    # Assert: 驗證分類結果是否正確
    assert actual_category == expected_category


def test_very_low_bmi():
    """測試極低 BMI 值"""
    # Arrange: 準備測試資料 - BMI 值為 10.0（極低值）
    bmi = 10.0
    expected_category = "體重過輕"
    
    # Act: 執行要測試的函數
    actual_category = get_bmi_category(bmi)
    
    # Assert: 驗證分類結果是否正確
    assert actual_category == expected_category


def test_very_high_bmi():
    """測試極高 BMI 值"""
    # Arrange: 準備測試資料 - BMI 值為 50.0（極高值）
    bmi = 50.0
    expected_category = "重度肥胖"
    
    # Act: 執行要測試的函數
    actual_category = get_bmi_category(bmi)
    
    # Assert: 驗證分類結果是否正確
    assert actual_category == expected_category


def test_decimal_bmi_in_normal_range():
    """測試正常範圍內的小數 BMI 值"""
    # Arrange: 準備測試資料 - BMI 值為 22.5（正常範圍內的小數值）
    bmi = 22.5
    expected_category = "正常範圍"
    
    # Act: 執行要測試的函數
    actual_category = get_bmi_category(bmi)
    
    # Assert: 驗證分類結果是否正確
    assert actual_category == expected_category


def test_decimal_bmi_in_overweight_range():
    """測試過重範圍內的小數 BMI 值"""
    # Arrange: 準備測試資料 - BMI 值為 25.5（過重範圍內的小數值）
    bmi = 25.5
    expected_category = "過重"
    
    # Act: 執行要測試的函數
    actual_category = get_bmi_category(bmi)
    
    # Assert: 驗證分類結果是否正確
    assert actual_category == expected_category


def test_decimal_bmi_in_mild_obesity_range():
    """測試輕度肥胖範圍內的小數 BMI 值"""
    # Arrange: 準備測試資料 - BMI 值為 28.3（輕度肥胖範圍內的小數值）
    bmi = 28.3
    expected_category = "輕度肥胖"
    
    # Act: 執行要測試的函數
    actual_category = get_bmi_category(bmi)
    
    # Assert: 驗證分類結果是否正確
    assert actual_category == expected_category


def test_decimal_bmi_in_moderate_obesity_range():
    """測試中度肥胖範圍內的小數 BMI 值"""
    # Arrange: 準備測試資料 - BMI 值為 32.7（中度肥胖範圍內的小數值）
    bmi = 32.7
    expected_category = "中度肥胖"
    
    # Act: 執行要測試的函數
    actual_category = get_bmi_category(bmi)
    
    # Assert: 驗證分類結果是否正確
    assert actual_category == expected_category


def test_exact_boundary_24():
    """測試 BMI 值剛好為 24 的邊界情況"""
    # Arrange: 準備測試資料 - BMI 值為 24.0（從正常轉為過重的臨界點）
    bmi = 24.0
    expected_category = "過重"
    
    # Act: 執行要測試的函數
    actual_category = get_bmi_category(bmi)
    
    # Assert: 驗證分類結果是否正確
    assert actual_category == expected_category
