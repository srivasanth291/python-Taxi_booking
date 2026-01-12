class Taxi:
    def __init__(self,taxi_id):
        self.taxi_id=taxi_id
        self.current_location='A'
        self.Total_earning=0
        self.free_time=0
        self.bookings=[]

    def taxi_assign(self,booking):
        self.bookings.append(booking)
        self.Total_earning+=booking.amount
        self.current_location=booking.drop
        self.free_time=booking.droptime
