from datetime import datetime

def check_duplicate_id(
    flight_id,
    flights
):
    for flight in flights:
        if flight["flight_id"] == flight_id:
            return True
    return False


def add_new_flight(flights):

    flight_id = input(
        "Mã chuyến bay: "
    ).strip().upper()

    if check_duplicate_id(
        flight_id,
        flights
    ):
        print("Mã đã tồn tại!")
        return

    try:
        passengers = int(
            input("Số khách: ")
        )

        depart_time = input(
            "Giờ cất cánh: "
        )

        datetime.strptime(
            depart_time,
            "%Y-%m-%d %H:%M:%S"
        )

        duration = int(
            input("Số phút bay: ")
        )

        flights.append({
            "flight_id": flight_id,
            "passengers": passengers,
            "depart_time": depart_time,
            "duration_min": duration
        })

        print("Thêm thành công!")

    except ValueError:
        print(
            "Sai định dạng thời gian!"
        )