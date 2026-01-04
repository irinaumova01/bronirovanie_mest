# Проект "Бронирование мест"
# Список мест будет в виде списка кортежей

# [('Б1','свободно'), ('Б2','свободно')]
# чтобы не выходила неожиданная ошибка, нужно кортеж заменить на список
# i=seats.index((seat_name, "свободно"))
# seats=[(f"Б{i}", "свободно") for i in range(1,10)]

from tkinter import *
from tkinter import messagebox as mb


def book_seat(event=None):
    s=seat_entry.get()
    try:
        if seats[s]=="свободно":
            seats[s]="забронировано"
            update_canvas()
            mb.showinfo("Успех", f"Место {s} успешно забронировано.")
        else:
            mb.showinfo("Ошибка", f"Место {s} уже забронировано или не существует.")
    except KeyError:
        mb.showinfo("Ошибка", f"Место {s} не существует.")


def update_canvas():
    canvas.delete("all")
    for i, (seat, status) in enumerate(seats.items()):
        x=i*40+20
        y=20
        color="green" if status=="свободно" else "red"
        canvas.create_rectangle(x,y, x+30, y+30, fill=color)
        canvas.create_text(x+15,y+15,text=seat)


def cancel_booking(event=None):
    s=cancel_seat_entry.get()
    try:
        if seats[s]=="забронировано":
            seats[s]="свободно"
            update_canvas()
            mb.showinfo("Успех", f"Бронь места {s} успешно отменена.")
        else:
            mb.showinfo("Ошибка", f"Место {s} не забронировано или не существует.")
    except KeyError:
        mb.showinfo("Ошибка", f"Место {s} не существует.")


window=Tk()
window.title("Бронирование мест")
window.geometry("400x350")

canvas=Canvas(width=400, height=60) #холст на окне
canvas.pack(pady=10) #отступ

seats={f"Б{i}": "свободно" for i in range(1,10)}
#print(seats)

update_canvas()

# Добавляем легенду
legend_frame = Frame(window)
legend_frame.pack(pady=10)

# Свободно
green_square = Canvas(legend_frame, width=20, height=20, bg="green")
green_square.grid(row=0, column=0)

green_label = Label(legend_frame, text="Свободно")
green_label.grid(row=0, column=1)

# Забронировано
red_square = Canvas(legend_frame, width=20, height=20, bg="red")
red_square.grid(row=1, column=0)

red_label = Label(legend_frame, text="Забронировано")
red_label.grid(row=1, column=1)

#####

seat_entry=Entry()
seat_entry.pack(pady=10)
seat_entry.focus()
seat_entry.bind("<Return>", book_seat)

Button(text="Забронировать место", command=book_seat).pack(pady=10)

cancel_seat_entry=Entry()
cancel_seat_entry.pack(pady=10)
cancel_seat_entry.bind("<Return>",cancel_booking)

Button(text="Отменить бронь", command=cancel_booking).pack(pady=10)

window.mainloop()