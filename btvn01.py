username = ""
title = ""
description = ""
hashtags = ""

while True:
    print("\n===== HỆ THỐNG KIỂM DUYỆT TIKTOK =====")
    print("1. Nhập dữ liệu và xem báo cáo")
    print("2. Chuẩn hóa tên tài khoản")
    print("3. Kiểm tra hashtag hợp lệ")
    print("4. Tìm và thay thế từ khóa")
    print("5. Thoát")

    choice = input("Chọn chức năng: ")
    if choice == "1":
        username = input("Nhập tên tài khoản: ")
        title = input("Nhập tiêu đề video: ")
        description = input("Nhập mô tả video: ")
        hashtags = input("Nhập hashtag (cách nhau dấu phẩy): ")
        if username.strip() == "":
            print("Tên tài khoản không được rỗng")
            continue
        if description.strip() == "":
            print("Mô tả video không được rỗng")
            continue
        username = username.strip()
        title = title.strip().title()
        description = description.strip()
        hashtag_list = hashtags.split(",")

        print("\n===== BÁO CÁO =====")
        print("Tên tài khoản:", username)
        print("Tiêu đề:", title)
        print("Mô tả:", description)

        print("Độ dài mô tả:", len(description))

        words = description.split()
        print("Số lượng từ:", len(words))

        print("Danh sách hashtag:")
        for tag in hashtag_list:
            print(tag.strip())

        print("Số lượng hashtag:", len(hashtag_list))

        print("Mô tả chữ thường:")
        print(description.lower())

        print("Mô tả chữ hoa:")
        print(description.upper())

    elif choice == "2":
        user = input("Nhập tên tài khoản: ")

        if user.strip() == "":
            print("Tên tài khoản không được rỗng")
        else:
            user = user.strip().lower()

            if user.startswith("@") == False:
                user = "@" + user

            print("Tài khoản chuẩn hóa:", user)

    elif choice == "3":
        tag = input("Nhập hashtag: ")

        if tag == "":
            print("Hashtag không được rỗng")

        elif tag.startswith("#") == False:
            print("Hashtag phải bắt đầu bằng #")

        elif " " in tag:
            print("Hashtag không được chứa khoảng trắng")

        elif len(tag) < 2:
            print("Hashtag phải có ít nhất 2 ký tự")

        else:
            text = tag[1:]

            if text.replace("_", "").isalnum():
                print("Hashtag hợp lệ")

                if hashtags == "":
                    hashtags = tag
                else:
                    hashtags = hashtags + "," + tag

            else:
                print("Hashtag chỉ được chứa chữ, số hoặc _")

    elif choice == "4":
        if description == "":
            print("Chưa có mô tả video")
        else:
            old_word = input("Nhập từ cần tìm: ")
            new_word = input("Nhập từ thay thế: ")

            if old_word in description:
                count = description.count(old_word)

                description = description.replace(old_word, new_word)

                print("Mô tả sau khi thay:")
                print(description)

                print("Số lần xuất hiện:", count)

            else:
                print("Không tìm thấy từ khóa")

    elif choice == "5":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ")