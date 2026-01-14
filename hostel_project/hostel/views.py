from django.shortcuts import render, redirect
from django.http import HttpResponse

# In-memory data (NO DATABASE)
# students = []   # list of dicts
# rooms = {
#     101: None,
#     102: None,
#     103: None,
#     104: None
# }
# def home(request):
#     return render(request, "home.html")

# # Create your views here.
# def add_student(request):
#     if request.method == "POST":
#         name = request.POST['name']
#         usn = request.POST['usn']

#         students.append({
#             "name": name,
#             "usn": usn,
#             "room": None
#         })
#         return redirect("home")

#     return render(request, "add_student.html")

# def assign_room(request):
#     if request.method == "POST":
#         usn = request.POST['usn']
#         room_no = int(request.POST['room'])

#         for student in students:
#             if student["usn"] == usn and rooms[room_no] is None:
#                 student["room"] = room_no
#                 rooms[room_no] = usn

#         return redirect("home")

#     return render(request, "assign_room.html", {"rooms": rooms})

# def availability(request):
#     return render(request, "availability.html", {"rooms": rooms})

# def vacate_room(request):
#     if request.method == "POST":
#         room_no = int(request.POST['room'])

#         if rooms[room_no]:
#             for student in students:
#                 if student["room"] == room_no:
#                     student["room"] = None
#             rooms[room_no] = None

#         return redirect("home")

#     return render(request, "vacate.html", {"rooms": rooms})



# from django.shortcuts import render, redirect

# In-memory storage
students = []

rooms = {
    101: [],
    102: [],
    103: [],
    104: []
}

MAX_CAPACITY = 4


def home(request):
    return render(request, "home.html")


# ---------------- ADD STUDENT ----------------
# def add_student(request):
#     if request.method == "POST":
#         name = request.POST.get("name")
#         usn = request.POST.get("usn")

#         students.append({
#             "name": name,
#             "usn": usn,
#             "room": None
#         })
#         return redirect("students")

#     return render(request, "add_student.html")

from django.shortcuts import render, redirect

def add_student(request):
    if request.method == 'POST':
        name = request.POST['name']
        usn = request.POST['usn']
        students.append({'name': name, 'usn': usn, 'room': None})
        return redirect('home')
    return render(request, 'add_student.html')


# ---------------- LIST STUDENTS ----------------
def student_list(request):
    return render(request, "students.html", {"students": students})


# ---------------- ASSIGN ROOM ----------------
def assign_room(request):
    if request.method == "POST":
        usn = request.POST.get("usn")
        room_no = int(request.POST.get("room"))

        if len(rooms[room_no]) < MAX_CAPACITY:
            for student in students:
                if student["usn"] == usn and student["room"] is None:
                    student["room"] = room_no
                    rooms[room_no].append(usn)
                    break

        return redirect("students")

    available_rooms = {
        room: len(members)
        for room, members in rooms.items()
        if len(members) < MAX_CAPACITY
    }

    return render(request, "assign_room.html", {
        "rooms": available_rooms,
        "capacity": MAX_CAPACITY
    })


# ---------------- AVAILABILITY ----------------
def availability(request):
    return render(request, "availability.html", {
        "rooms": rooms,
        "capacity": MAX_CAPACITY
    })


# ---------------- VACATE ROOM ----------------
def vacate_room(request):
    if request.method == "POST":
        usn = request.POST.get("usn")

        for student in students:
            if student["usn"] == usn and student["room"] is not None:
                room_no = student["room"]
                rooms[room_no].remove(usn)
                student["room"] = None
                break

        return redirect("students")

    occupied_students = [s for s in students if s["room"] is not None]

    return render(request, "vacate.html", {
        "students": occupied_students
    })
