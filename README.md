# 🚌 Bus Booking App

A Django-based bus booking application that allows users to search, view, and book buses for travel between different cities.

## Features

✅ **Search Buses** - Find buses by source and destination cities  
✅ **View Bus Details** - See departure time, arrival time, price, and available seats  
✅ **Book Buses** - Complete booking with passenger information  
✅ **Admin Dashboard** - Manage buses and bookings  
✅ **Responsive Design** - Beautiful UI with gradient styling  
✅ **Seat Management** - Track available seats for each bus  

## Tech Stack

- **Backend**: Django 6.0.6
- **Database**: SQLite3
- **Frontend**: HTML, CSS
- **Python**: 3.x

## Project Structure

```
bus-booking-app/
├── booking/                          # Main app
│   ├── migrations/                   # Database migrations
│   ├── templates/booking/
│   │   ├── home.html                # Search page
│   │   ├── bus_list.html            # Bus listing page
│   │   └── book_bus.html            # Booking page
│   ├── models.py                    # Bus and Booking models
│   ├── views.py                     # View logic
│   ├── urls.py                      # App URLs
│   ├── admin.py                     # Admin configuration
│   └── apps.py                      # App configuration
├── busbooking/                      # Project settings
│   ├── settings.py                  # Django settings
│   ├── urls.py                      # Main URLs
│   ├── wsgi.py
│   └── asgi.py
├── manage.py                        # Django management
├── db.sqlite3                       # SQLite database
└── README.md
```

## Installation

### 1. Clone the repository
```bash
git clone https://github.com/Nirmala-01/bus-booking-devops.git
cd bus-booking-app
```

### 2. Create virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install django
```

### 4. Run migrations
```bash
python3 manage.py migrate
```

### 5. Create superuser (Admin)
```bash
python3 manage.py createsuperuser
```

Or use default credentials:
- **Username**: `admin`
- **Password**: `admin123`

### 6. Start the server
```bash
python3 manage.py runserver 8002
```

## Usage

### User Flow

1. **Home Page** - Visit `http://127.0.0.1:8002/`
2. **Search** - Enter source and destination cities
3. **View Buses** - See available buses with prices and seats
4. **Book** - Click "Book Now" and enter passenger details
5. **Confirmation** - Booking confirmed!

### Admin Panel

Access admin at: `http://127.0.0.1:8002/admin/`

**Default Credentials:**
- Username: `admin`
- Password: `admin123`

**Admin Functions:**
- Add/Edit/Delete buses
- View all bookings
- Manage passenger information
- Track seat availability

## Database Models

### Bus Model
- `name` - Bus name
- `route` - Route description
- `source` - Starting city
- `destination` - Ending city
- `departure_time` - Departure time
- `arrival_time` - Arrival time
- `price` - Ticket price
- `total_seats` - Total capacity
- `available_seats` - Currently available seats
- `created_at` - Creation timestamp

### Booking Model
- `passenger_name` - Passenger name
- `passenger_email` - Passenger email
- `passenger_phone` - Passenger phone
- `bus` - Foreign key to Bus
- `seats_booked` - Number of seats booked
- `total_price` - Total booking price
- `booking_date` - Booking timestamp
- `status` - Booking status (pending/confirmed/cancelled)

## Sample Data

The app comes pre-loaded with 5 sample buses:
1. Express Bus 101 - Mumbai to Delhi (₹1,500)
2. Comfort Bus 202 - Delhi to Bangalore (₹2,000)
3. Luxury Bus 303 - Mumbai to Pune (₹800)
4. Night Coach 404 - Bangalore to Chennai (₹1,200)
5. Swift Bus 505 - Hyderabad to Mumbai (₹1,800)

## API Endpoints

- `GET /` - Home page (search)
- `GET /buses/` - List buses with filters
- `GET/POST /booking/<bus_id>/` - Book a bus

## Future Enhancements

- ✨ User authentication and login
- ✨ Payment integration
- ✨ Email confirmations
- ✨ Booking history
- ✨ Cancel bookings
- ✨ Rating and reviews
- ✨ Mobile app
- ✨ API endpoints for mobile

## Troubleshooting

### Port already in use
```bash
python3 manage.py runserver 8003
```

### Virtual environment not activated
```bash
source venv/bin/activate
```

### Database issues
```bash
python3 manage.py migrate --run-syncdb
```

## License

MIT License

## Author

Nirmala S

## Support

For issues or feature requests, please open an issue on GitHub.

---

**Happy Booking! 🚌✨**
