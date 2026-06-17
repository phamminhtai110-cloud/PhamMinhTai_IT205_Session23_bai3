import os

def create_log_folder():

    if not os.path.exists(
        "aviation_logs"
    ):
        os.mkdir(
            "aviation_logs"
        )

        print(
            "Tạo thư mục thành công!"
        )

    else:
        print(
            "Thư mục đã tồn tại."
        )