class NetflixAccount:
    """
    NetflixAccount represents a user account with encapsulated password and plan.
    Demonstrates OOP concepts: encapsulation, class/static methods, and properties.
    """

    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email):
        self.email = email
        self.__password = ""
        self.__plan = "Basic"
        self.profiles = []

    @property
    def password(self):
        """
        Return masked password to protect sensitive data.
        """
        return "********"

    @password.setter
    def password(self, new_password):
        """
        Set password with validation (min length = 6).
        Raise ValueError if invalid.
        """
        if len(new_password) < 6:
            raise ValueError("Password is too short")
        self.__password = new_password

    @property
    def plan(self):
        """
        Read-only property for subscription plan.
        """
        return self.__plan

    @staticmethod
    def validate_email(email):
        """
        Validate email format (must contain '@' and '.').
        """
        return "@" in email and "." in email

    @classmethod
    def update_max_profiles(cls, new_limit):
        """
        Update global max profiles policy.
        """
        cls.max_profiles = new_limit

    def add_profile(self, profile_name):
        """
        Add new profile if limit not exceeded.
        """
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print("Đã đạt giới hạn số lượng Profile trên tài khoản này")
            return
        self.profiles.append(profile_name)
        print(f"Đã thêm profile: {profile_name}")

    def upgrade_plan(self, new_plan):
        """
        Upgrade subscription plan if valid.
        """
        valid_plans = ["Basic", "Standard", "Premium"]
        if new_plan not in valid_plans:
            print("Gói cước không hợp lệ")
            return
        self.__plan = new_plan
        print(f"Đã nâng cấp gói lên: {new_plan}")

    def display_info(self):
        """
        Display account information.
        """
        print("--- ACCOUNT INFO ---")
        print(f"Platform: {NetflixAccount.platform_name}")
        print(f"Email: {self.email}")
        print(f"Password: {self.password}")
        print(f"Plan: {self.plan}")
        print(f"Profiles: {', '.join(self.profiles) if self.profiles else 'None'}")


current_account = None

while True:
    print("\n===== NETFLIX ACCOUNT MANAGER =====")
    print("1. Đăng ký tài khoản mới")
    print("2. Xem thông tin tài khoản")
    print("3. Thêm người xem")
    print("4. Nâng cấp gói cước")
    print("5. Cập nhật chính sách Netflix")
    print("6. Thoát chương trình")
    print("===================================")

    choice = input("Chọn chức năng (1-6): ")

    if choice == "1":
        print("--- REGISTER ---")
        email = input("Nhập email: ")

        if not NetflixAccount.validate_email(email):
            print("Email không hợp lệ, vui lòng chứa ký tự '@' và '.'")
            continue

        account = NetflixAccount(email)

        while True:
            try:
                password = input("Nhập mật khẩu: ")
                account.password = password
                break
            except ValueError as e:
                print(e)

        current_account = account
        print("Đăng ký thành công!")

    elif choice == "2":
        if current_account is None:
            print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
        else:
            current_account.display_info()

    elif choice == "3":
        if current_account is None:
            print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
            continue

        profile_name = input("Nhập tên profile: ")
        current_account.add_profile(profile_name)

    elif choice == "4":
        if current_account is None:
            print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
            continue

        print("Các gói: Basic, Standard, Premium")
        plan = input("Chọn gói: ")
        current_account.upgrade_plan(plan)

    elif choice == "5":
        try:
            new_limit = int(input("Nhập giới hạn profile mới: "))
            NetflixAccount.update_max_profiles(new_limit)
            print(f"Đã cập nhật giới hạn Profile toàn hệ thống thành {new_limit}")
        except:
            print("Dữ liệu không hợp lệ")

    elif choice == "6":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ")