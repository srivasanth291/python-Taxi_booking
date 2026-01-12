class Booking:
    booking_count=1
    def __init__(self,customer_id,pick,drop,picktime,droptime,amount):
        self.booking_id=Booking.booking_count
        Booking.booking_count+=1

        self.customer_id=customer_id
        self.pick=pick
        self.drop=drop
        self.picktime=picktime
        self.droptime=droptime
        self.amount=amount