from logistics import (
    show_flight_schedule
)

from manager import (
    add_new_flight
)

from time_helper import (
    calculate_eta
)

from file_helper import (
    create_log_folder
)

flights = [
    {
        "flight_id": "RA001",
        "passengers": 154,
        "depart_time":
        "2026-06-15 08:00:00",
        "duration_min": 120
    },
    {
        "flight_id": "RA002",
        "passengers": 85,
        "depart_time":
        "2026-06-15 13:30:00",
        "duration_min": 45
    }
]

while True:

    print("\n1.Xem")
    print("2.Thêm")
    print("3.ETA")
    print("4.Tạo log")
    print("5.Thoát")

    try:
        choice = int(
            input("Chọn: ")
        )

        if choice == 1:
            show_flight_schedule(
                flights
            )

        elif choice == 2:
            add_new_flight(
                flights
            )

        elif choice == 3:
            flight_id = input(
                "Mã chuyến bay: "
            )

            calculate_eta(
                flight_id,
                flights
            )

        elif choice == 4:
            create_log_folder()

        elif choice == 5:
            print("Tạm biệt!")
            break

        else:
            print("Chọn 1-5")

    except ValueError:
        print(
            "Vui lòng nhập số!"
        )