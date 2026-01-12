from booking import Booking
from taxi import Taxi
class TaxibookingSystem:
    route=["A","B",'C','D','E','F']
    def __init__(self,taxis):
        self.taxis=taxis

    def book_taxi(self,customer_id,pick,drop,picktime):
        free_taxis=[t for t in self.taxis if t.free_time<=picktime]
        if not free_taxis:
            print('No taxi available.booking rejected')
            return None
        samepoint=[t for t in free_taxis if t.current_location==pick]
        if samepoint:
            taxi=min(samepoint,key = lambda t: t.Total_earning)
        else:
            taxi=min(free_taxis,key = lambda t:(abs(ord(t.current_location)-ord(pick)),t.Total_earning))
        distance=self.distance(pick,drop)
        drop_time=self.time(pick,drop)+picktime
        fare=self.fare(distance)
        booking=Booking(customer_id,pick,drop,picktime,drop_time,fare)
        taxi.taxi_assign(booking)
        print(f"Taxi-{taxi.taxi_id} is alloted")
        return booking

    def distance(self,pick,drop):
        return abs(TaxibookingSystem.route.index(drop)-TaxibookingSystem.route.index(pick))*15

    def time(self,pick,drop):
        return abs(TaxibookingSystem.route.index(drop)-TaxibookingSystem.route.index(pick))

    def fare(self,distance):
        return 100 if distance <= 5 else 100+(distance-5)*10    