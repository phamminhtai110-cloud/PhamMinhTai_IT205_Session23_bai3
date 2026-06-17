from datetime import (
    datetime,
    timedelta
)

def calculate_eta(
    flight_id,
    flights
):
    for flight in flights:

        if (
            flight["flight_id"]
            ==
            flight_id.upper()
        ):

            depart = datetime.strptime(
                flight["depart_time"],
                "%Y-%m-%d %H:%M:%S"
            )

            eta = depart + timedelta(
                minutes=
                flight["duration_min"]
            )

            print(
                "ETA:",
                eta
            )

            return

    print(
        "Không tìm thấy chuyến bay!"
    )