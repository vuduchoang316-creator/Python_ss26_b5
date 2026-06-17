from abc import ABC, abstractmethod

class Companion(ABC):
    def __init__(self, name: str, level: int = 1, **kwargs):
        self.name = name
        self.level = level

    @abstractmethod
    def unleash_skill(self):
        pass

    def __add__(self, other):
        if type(self) is not type(other):
            raise TypeError("Chỉ có thể lai tạo 2 sinh vật cùng loài!")
        
        new_name = f"{self.name} {other.name}"
        new_level = max(self.level, other.level) + 1
        
        init_args = {"name": new_name, "level": new_level}
        if hasattr(self, "bonus_atk") and hasattr(other, "bonus_atk"):
            init_args["bonus_atk"] = self.bonus_atk + other.bonus_atk
        if hasattr(self, "bonus_speed") and hasattr(other, "bonus_speed"):
            init_args["bonus_speed"] = self.bonus_speed + other.bonus_speed
            
        return type(self)(**init_args)

class Pet(Companion):
    def __init__(self, name: str, bonus_atk: float, level: int = 1, **kwargs):
        super().__init__(name=name, level=level, **kwargs)
        self.bonus_atk = bonus_atk

    def unleash_skill(self):
        print(f">> {self.name} gầm gừ: Tấn công kẻ thù, gây {self.bonus_atk} sát thương!")

class Mount(Companion):
    def __init__(self, name: str, bonus_speed: float, level: int = 1, **kwargs):
        super().__init__(name=name, level=level, **kwargs)
        self.bonus_speed = bonus_speed

    def unleash_skill(self):
        print(f">> {self.name} hí vang: Tăng tốc độ di chuyển thêm {self.bonus_speed} điểm!")

class Dragon(Pet, Mount):
    def __init__(self, name: str, bonus_atk: float, bonus_speed: float, level: int = 1, **kwargs):
        super().__init__(name=name, bonus_atk=bonus_atk, bonus_speed=bonus_speed, level=level, **kwargs)

    def unleash_skill(self):
        print(f">> {self.name} thị uy:")
        print(f"   - Tấn công kẻ thù, gây {self.bonus_atk} sát thương!")
        print(f"   - Tăng tốc độ di chuyển thêm {self.bonus_speed} điểm!")

def main():
    active_companions = []

    while True:
        print("\n===== HỆ THỐNG BẠN ĐỒNG HÀNH RIKKEI RPG =====")
        print("1. Xem đội hình sinh vật")
        print("2. Triệu hồi Thú cưng (Pet) hoặc Thú cưỡi (Mount)")
        print("3. Triệu hồi Rồng Thần (Dragon)")
        print("4. Lai tạo sinh vật (Operator Overloading)")
        print("5. Xuất chiến (Polymorphism)")
        print("6. Thoát hệ thống")
        print("=============================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print("\n--- ĐỘI HÌNH SINH VẬT HIỆN TẠI ---")
            if not active_companions:
                print("Đội hình đang trống. Hãy triệu hồi thêm sinh vật!")
                continue
                
            for idx, companion in enumerate(active_companions, start=1):
                c_type = companion.__class__.__name__
                if isinstance(companion, Dragon):
                    print(f"{idx}. [{c_type}] {companion.name} | Cấp: {companion.level} | Atk: +{companion.bonus_atk} | Speed: +{companion.bonus_speed}")
                elif isinstance(companion, Pet):
                    print(f"{idx}. [{c_type}] {companion.name} | Cấp: {companion.level} | Atk: +{companion.bonus_atk}")
                elif isinstance(companion, Mount):
                    print(f"{idx}. [{c_type}] {companion.name} | Cấp: {companion.level} | Speed: +{companion.bonus_speed}")

        elif choice == "2":
            print("\n--- TRIỆU HỒI SINH VẬT THƯỜNG ---")
            print("1. Thú cưng (Pet)\n2. Thú cưỡi (Mount)")
            sub_choice = input("Chọn loại sinh vật: ").strip()
            
            if sub_choice not in ["1", "2"]:
                print("\nLựa chọn không hợp lệ!")
                continue
                
            name = input("Nhập tên sinh vật: ").strip()
            if not name:
                print("\nTên không được để trống!")
                continue
                
            try:
                stat = float(input("Nhập chỉ số (Atk hoặc Speed): "))
                if stat <= 0:
                    print("\nChỉ số phải lớn hơn 0!")
                    continue
                
                if sub_choice == "1":
                    active_companions.append(Pet(name=name, bonus_atk=stat))
                else:
                    active_companions.append(Mount(name=name, bonus_speed=stat))
                print(f"\n>> Triệu hồi thành công!")
            except ValueError:
                print("\nLỗi: Vui lòng nhập đúng định dạng số!")

        elif choice == "3":
            print("\n--- TRIỆU HỒI RỒNG THẦN (DRAGON) ---")
            name = input("Nhập tên Rồng Thần: ").strip()
            if not name:
                print("\nTên không được để trống!")
                continue
                
            try:
                atk = float(input("Nhập chỉ số sức mạnh (bonus_atk): "))
                speed = float(input("Nhập chỉ số tốc độ (bonus_speed): "))
                if atk <= 0 or speed <= 0:
                    print("\nChỉ số phải lớn hơn 0!")
                    continue
                    
                active_companions.append(Dragon(name=name, bonus_atk=atk, bonus_speed=speed))
                print(f"\n>> Triệu hồi thành công Rồng Thần: {name}!")
            except ValueError:
                print("\nLỗi: Vui lòng nhập đúng định dạng số!")

        elif choice == "4":
            print("\n--- LAI TẠO SINH VẬT ---")
            if len(active_companions) < 2:
                print("Bạn cần có ít nhất 2 sinh vật để thực hiện lai tạo!")
                continue
                
            for idx, companion in enumerate(active_companions, start=1):
                print(f"{idx}. {companion.name} ({companion.__class__.__name__})")
                
            try:
                idx1 = int(input("Chọn sinh vật 1: ")) - 1
                idx2 = int(input("Chọn sinh vật 2: ")) - 1
                
                if not (0 <= idx1 < len(active_companions) and 0 <= idx2 < len(active_companions)):
                    print("\nVị trí sinh vật chọn không hợp lệ!")
                    continue
                if idx1 == idx2:
                    print("\nKhông thể lai tạo một sinh vật với chính nó!")
                    continue
                    
                obj1 = active_companions[idx1]
                obj2 = active_companions[idx2]
                
                try:
                    new_beast = obj1 + obj2
                    
                    if idx1 > idx2:
                        active_companions.pop(idx1)
                        active_companions.pop(idx2)
                    else:
                        active_companions.pop(idx2)
                        active_companions.pop(idx1)
                        
                    active_companions.append(new_beast)
                    print(f"\n>> Lai tạo thành công! Nhận được: {new_beast.name} (Cấp {new_beast.level})")
                except TypeError as e:
                    print(f"\nTypeError: {e}")
            except ValueError:
                print("\nLỗi: Vui lòng nhập số thứ tự!")

        elif choice == "5":
            print("\n--- XUẤT CHIẾN (KÍCH HOẠT KỸ NĂNG) ---")
            if not active_companions:
                print("Không có sinh vật nào xuất chiến!")
                continue
            for companion in active_companions:
                companion.unleash_skill()

        elif choice == "6":
            print("\nĐóng hệ thống Companion. Hẹn gặp lại!")
            break
        else:
            print("\nLựa chọn không hợp lệ, vui lòng chọn từ 1 đến 6.")

if __name__ == "__main__":
    print("--- KHỞI ĐỘNG HỆ THỐNG KIỂM TRA BẢO MẬT CORE ---")
    try:
        invalid_obj = Companion("Lỗi Hệ Thống")
    except TypeError as e:
        print(f">> Chặn Bẫy 1 thành công: {e}")
        
    p1 = Pet("Sói Trắng", bonus_atk=50)
    p2 = Pet("Sói Đen", bonus_atk=60)
    p3 = p1 + p2
    print(f">> Lai tạo p1 + p2 thành công: Tên='{p3.name}', Cấp={p3.level}, Atk={p3.bonus_atk}")
    
    m1 = Mount("Hắc Mã", bonus_speed=20)
    try:
        failed_mix = p1 + m1
    except TypeError as e:
        print(f">> Chặn thành công lai tạo sai loài: {e}")
        
    try:
        failed_mix2 = p1 + 100
    except TypeError as e:
        print(f">> Chặn thành công lai tạo với số: {e}")
        
    d1 = Dragon("Rồng Lửa", bonus_atk=500, bonus_speed=200)
    print(f">> Kiểm tra MRO Dragon: Atk={d1.bonus_atk}, Speed={d1.bonus_speed}")
    
    print("\n--- BẮT ĐẦU VÀO MENU CHÍNH ---")
    main()