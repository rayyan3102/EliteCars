from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# ==========================================
# ONLY 2 SIMPLE CLASSES - PERFECT FOR BEGINNERS
# ==========================================

class Car:
    """
    SIMPLE CAR CLASS - Represents one car
    
    Think of this as a "blueprint" for creating car objects.
    Every car we create will have these properties.
    """
    
    def __init__(self, car_id, name, price):
        """
        CONSTRUCTOR method - Called when creating a new car object
        
        self = the car object being created
        car_id, name, price = data we give when creating the car
        
        Example: car1 = Car(1, "Rolls Royce", 1500)
        """
        self.id = car_id      # Attribute: unique ID
        self.name = name      # Attribute: car name
        self.price = price    # Attribute: daily price
        self.available = True # Attribute: availability status
        
        # All cars start as available
    
    def book(self):
        """
        METHOD: Action the car can perform
        
        This is like a function that belongs to the car object.
        It changes the car's availability.
        """
        if self.available:
            self.available = False  # Mark as booked
            return True
        return False
    
    # That's it! Only 2 methods (__init__ and book) and 4 attributes


class CarRental:
    """
    SIMPLE RENTAL SYSTEM CLASS - Manages all cars
    
    This is like a "manager" that handles all car objects.
    It stores cars in a list and provides methods to work with them.
    """
    
    def __init__(self):
        """
        CONSTRUCTOR - Initializes the rental system
        """
        self.cars = []        # List to store Car objects
        self.bookings = []    # List to store bookings
        self.add_default_cars()
    
    def add_default_cars(self):
        """
        METHOD: Adds some cars to the system
        
        Notice how we create Car OBJECTS from the Car CLASS
        """
        cars_data = [
            (1, "Rolls Royce Phantom", 1500),
            (2, "Mercedes S-Class", 800),
            (3, "BMW 7 Series", 750),
            (4, "Audi R8", 1200),
            (5, "Porsche 911", 1100),
            (6, "Range Rover", 900),
            (7, "Tesla Model S", 700),
            (8, "Bentley GT", 1300)
        ]
        
        for car_id, name, price in cars_data:
            # Create a Car object and add to list
            car = Car(car_id, name, price)
            self.cars.append(car)
    
    def get_all_cars(self):
        """METHOD: Returns all cars"""
        return self.cars
    
    def find_car(self, car_id):
        """METHOD: Finds a car by ID"""
        for car in self.cars:
            if car.id == car_id:
                return car
        return None
    
    def make_booking(self, car_id, customer_name):
        """METHOD: Books a car"""
        car = self.find_car(car_id)
        
        if car and car.available:
            # Use car's book() method
            if car.book():
                # Create booking record
                booking = {
                    'car_id': car.id,
                    'car_name': car.name,
                    'customer': customer_name,
                    'price': car.price
                }
                self.bookings.append(booking)
                return booking
        
        return None


# ==========================================
# CREATE ONE RENTAL SYSTEM OBJECT
# ==========================================
rental = CarRental()


# ==========================================
# SIMPLE FLASK ROUTES
# ==========================================

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/cars')
def show_cars():
    cars = rental.get_all_cars()
    return render_template('cars.html', cars=cars)

@app.route('/book/<int:car_id>')
def book_page(car_id):
    car = rental.find_car(car_id)
    if car:
        return render_template('booking.html', car=car)
    return "Car not found"

@app.route('/api/book', methods=['POST'])
def book_car():
    data = request.json
    
    try:
        car_id = int(data['car_id'])
        customer_name = data['name']
        
        booking = rental.make_booking(car_id, customer_name)
        
        if booking:
            return jsonify({
                'success': True,
                'booking': booking
            })
        else:
            return jsonify({'success': False, 'message': 'Car not available'})
    
    except:
        return jsonify({'success': False, 'message': 'Error'})


if __name__ == '__main__':
    print("=" * 50)
    print("🚗 SIMPLE CAR RENTAL SYSTEM STARTED")
    print("🌐 Open: http://localhost:5000")
    print("=" * 50)
    app.run(debug=True, port=5000)