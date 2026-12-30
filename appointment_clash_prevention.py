def check_appointment_clash(doctor_appointments, req_start, req_end, is_emergency=False):
    if req_start >= req_end:
        return "Error: Invalid time slot"

    has_clash = False

    for appt in doctor_appointments:
        if req_start < appt["end"] and req_end > appt["start"]:
            has_clash = True
            break

    if has_clash:
        if is_emergency:
            return "Clash detected: Emergency override requires doctor confirmation"
        else:
            return "Booking Rejected: Appointment clash detected"
    else:
        doctor_appointments.append({"start": req_start, "end": req_end})
        return "Booking Confirmed: Slot allocated"
