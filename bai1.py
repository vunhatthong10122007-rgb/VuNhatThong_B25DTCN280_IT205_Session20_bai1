# chương trình lại in ra dòng chữ ZeroDivisionError: division by zero 
# vì lỗi do phép tính đang thực hiện phép chia cho 0 

# Nếu chúng ta tạm xóa ShowMaker khỏi danh sách, thì khi xử lý đến Chovy, 
# màn hình Console sẽ in ra thông báo lỗi (Exception) tên là ValueError vì "ba" sai định dạng so với số là "3"

# cách đặt tên biến ds, x, n, k, d, a là ko tốt nếu đặt như này nếu người khác nhìn code sẽ ko hiểu gì 
# thay vào đó e sẽ viết là player_stats_list, player, name, kills, deaths, assists

# Việc tách công thức tính KDA ra thành một hàm riêng biệt (ví dụ: calculate_kda(kills, deaths, assists)) mang lại lợi ích như
# Làm rõ ràng công dụng của hàm đó, dễ dàng sửa chữa nếu có sai sót

# Dữ liệu thống kê: (Tên tuyển thủ, Kills, Deaths, Assists)
data = [
    ("Faker", "10", "2", "8"),      # Tuyển thủ 1: Dữ liệu bình thường
    ("ShowMaker", "15", "0", "10"), # Tuyển thủ 2: Không chết mạng nào (Deaths = 0)
    ("Chovy", "12", "ba", "5")      # Tuyển thủ 3: Lỗi API trả về chữ 'ba' thay vì số 3
]


def calculate_kda(kills, deaths, assists):
    return (kills + assists) / deaths


def process_player_ratings(player_stats_list):
    print("--- BẢNG XẾP HẠNG KDA ---")
    for player in player_stats_list:
        name = player[0]
        kills = player[1]
        deaths = player[2]
        assists = player[3]
        try: 
            kills_str = int(kills)
            deaths_str = int(deaths)
            assists_str = int(assists)

            kda = calculate_kda(kills_str, deaths_str, assists_str)
            print(f"Tuyển thủ {name} có chỉ số KDA là: {kda}")
        except ZeroDivisionError:
            print(f"Tuyển thủ {name}: KDA hoàn hảo (Perfect Game)!")
            continue
        except ValueError:
            print(f"Tuyển thủ {name}: Lỗi dữ liệu không hợp lệ!")
            continue
    print("--- HOÀN TẤT ---")
process_player_ratings(data)