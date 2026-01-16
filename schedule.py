from collections import defaultdict

# Schedule for each doctor
schedule = defaultdict(list)
schedule["Лікар УЗД 1"] = ["09:00", "10:00", "11:00", "12:00"]
schedule["Лікар УЗД 2"] = ["09:30", "10:30", "11:30"]

def get_available_times(doctor_name):
    """Returns the list of available times for the selected doctor."""
    return schedule[doctor_name] if doctor_name in schedule else []

def book_time(doctor_name, time):
    """Books a specific time slot for the selected doctor.
    Returns True if booking was successful, False if the time is already taken.
    """
    if time in schedule[doctor_name]:  # Перевірка конкретного лікаря
        schedule[doctor_name].remove(time)  # Видалення часу лише для обраного лікаря
        return True
    return False
