# (1) PHÂN TÍCH LỖI

# Lỗi hiện tại:
# Hệ thống dùng toán tử OR
# if donor_age >= 18 or donor_weight >= 50
# Chỉ cần đúng 1 điều kiện thì hệ thống cho phép hiến máu.

# Test case:
# donor_age = 16
# donor_weight = 55

# donor_age >= 18      -> False
# donor_weight >= 50   -> True
# False OR True -> True
# Hệ thống kết luận:
# "ĐỦ ĐIỀU KIỆN"

# Phân biệt AND và OR
# and:
# -> Tất cả điều kiện đều phải đúng
# or:
# -> Chỉ cần 1 điều kiện đúng
# Quy định hiến máu yêu cầu:
# - Đủ tuổi
# - Đủ cân nặng
# => Phải dùng AND

# (2) CODE ĐÃ SỬA

print('--- BLOOD DONOR SCREENING SYSTEM ---')
donor_age = int(input('Enter donor age: '))
donor_weight = float(input('Enter donor weight (kg): '))
if donor_age >= 18 and donor_weight >= 50:
    print('\nResult: ELIGIBLE.')
    print('Please proceed to the blood donation room.')
else:
    print('\nResult: NOT ELIGIBLE.')
    if donor_age < 18:
        print('- Reason: Donor is under 18 years old.')
    if donor_weight < 50:
        print('- Reason: Donor weight is below 50 kg.')
    print('Thank you for your interest.')