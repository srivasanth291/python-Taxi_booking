from taxi import Taxi
from booking_system import TaxibookingSystem
def display(taxis):
    for taxi in taxis:
        print(f'{taxi.taxi_id} Total Earning: Rs.{taxi.Total_earning}')
        for  b in taxi.bookings:
            print("BOOKINGID CUSTOMERID FROM TO PICKUP DROP AMOUNT")
            print(f'{b.booking_id:<10} {b.customer_id:<11} {b.pick:<5} {b.drop:<3} {b.picktime:<7} {b.droptime:5} {b.amount}')

taxis=[Taxi(i+1) for i in range(4)]
print(taxis)
system=TaxibookingSystem(taxis)

system.book_taxi(1,"A",'B',9)
system.book_taxi(2,"B",'D',9)
system.book_taxi(3,"B",'C',12)
system.book_taxi(4,"A",'B',9)
system.book_taxi(5,"A",'C',6)

'''system.book_taxi(6,"C",'D',9)
system.book_taxi(7,"A",'B',7)
system.book_taxi(8,"B",'D',4)'''

display(taxis)