import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os

CSV_FILE = 'workout_log.csv'

# Define headers for each type
HEADERS = [
    'Type', 'Date', 'Exercise', 'Sets', 'Reps', 'Weight', 'Duration', 'Distance', 'Notes'
]

def ensure_csv():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(HEADERS)

def save_entry(entry):
    ensure_csv()
    with open(CSV_FILE, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(entry)

class WorkoutLogger(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Workout Logger')
        self.geometry('400x400')
        self.create_widgets()

    def create_widgets(self):
        self.notebook = ttk.Notebook(self)
        self.strength_frame = ttk.Frame(self.notebook)
        self.cardio_frame = ttk.Frame(self.notebook)
        self.stretch_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.strength_frame, text='Strength')
        self.notebook.add(self.cardio_frame, text='Cardio')
        self.notebook.add(self.stretch_frame, text='Stretching')
        self.notebook.pack(expand=1, fill='both')

        # Strength Tab
        self.str_exercise = tk.StringVar()
        self.str_sets = tk.StringVar()
        self.str_reps = tk.StringVar()
        self.str_weight = tk.StringVar()
        self.str_date = tk.StringVar()
        self.str_notes = tk.StringVar()
        self._add_strength_widgets()

        # Cardio Tab
        self.cardio_exercise = tk.StringVar()
        self.cardio_duration = tk.StringVar()
        self.cardio_distance = tk.StringVar()
        self.cardio_date = tk.StringVar()
        self.cardio_notes = tk.StringVar()
        self._add_cardio_widgets()

        # Stretching Tab
        self.stretch_exercise = tk.StringVar()
        self.stretch_duration = tk.StringVar()
        self.stretch_date = tk.StringVar()
        self.stretch_notes = tk.StringVar()
        self._add_stretch_widgets()

    def _add_strength_widgets(self):
        f = self.strength_frame
        ttk.Label(f, text='Date (YYYY-MM-DD):').pack()
        ttk.Entry(f, textvariable=self.str_date).pack()
        ttk.Label(f, text='Exercise:').pack()
        ttk.Entry(f, textvariable=self.str_exercise).pack()
        ttk.Label(f, text='Sets:').pack()
        ttk.Entry(f, textvariable=self.str_sets).pack()
        ttk.Label(f, text='Reps:').pack()
        ttk.Entry(f, textvariable=self.str_reps).pack()
        ttk.Label(f, text='Weight:').pack()
        ttk.Entry(f, textvariable=self.str_weight).pack()
        ttk.Label(f, text='Notes:').pack()
        ttk.Entry(f, textvariable=self.str_notes).pack()
        ttk.Button(f, text='Save Strength', command=self.save_strength).pack(pady=10)

    def _add_cardio_widgets(self):
        f = self.cardio_frame
        ttk.Label(f, text='Date (YYYY-MM-DD):').pack()
        ttk.Entry(f, textvariable=self.cardio_date).pack()
        ttk.Label(f, text='Exercise:').pack()
        ttk.Entry(f, textvariable=self.cardio_exercise).pack()
        ttk.Label(f, text='Duration (min):').pack()
        ttk.Entry(f, textvariable=self.cardio_duration).pack()
        ttk.Label(f, text='Distance (km):').pack()
        ttk.Entry(f, textvariable=self.cardio_distance).pack()
        ttk.Label(f, text='Notes:').pack()
        ttk.Entry(f, textvariable=self.cardio_notes).pack()
        ttk.Button(f, text='Save Cardio', command=self.save_cardio).pack(pady=10)

    def _add_stretch_widgets(self):
        f = self.stretch_frame
        ttk.Label(f, text='Date (YYYY-MM-DD):').pack()
        ttk.Entry(f, textvariable=self.stretch_date).pack()
        ttk.Label(f, text='Exercise:').pack()
        ttk.Entry(f, textvariable=self.stretch_exercise).pack()
        ttk.Label(f, text='Duration (min):').pack()
        ttk.Entry(f, textvariable=self.stretch_duration).pack()
        ttk.Label(f, text='Notes:').pack()
        ttk.Entry(f, textvariable=self.stretch_notes).pack()
        ttk.Button(f, text='Save Stretch', command=self.save_stretch).pack(pady=10)

    def save_strength(self):
        entry = [
            'Strength',
            self.str_date.get(),
            self.str_exercise.get(),
            self.str_sets.get(),
            self.str_reps.get(),
            self.str_weight.get(),
            '', '',
            self.str_notes.get()
        ]
        save_entry(entry)
        messagebox.showinfo('Saved', 'Strength entry saved!')
        self._clear_strength()

    def save_cardio(self):
        entry = [
            'Cardio',
            self.cardio_date.get(),
            self.cardio_exercise.get(),
            '', '', '',
            self.cardio_duration.get(),
            self.cardio_distance.get(),
            self.cardio_notes.get()
        ]
        save_entry(entry)
        messagebox.showinfo('Saved', 'Cardio entry saved!')
        self._clear_cardio()

    def save_stretch(self):
        entry = [
            'Stretching',
            self.stretch_date.get(),
            self.stretch_exercise.get(),
            '', '', '',
            self.stretch_duration.get(),
            '',
            self.stretch_notes.get()
        ]
        save_entry(entry)
        messagebox.showinfo('Saved', 'Stretch entry saved!')
        self._clear_stretch()

    def _clear_strength(self):
        self.str_date.set('')
        self.str_exercise.set('')
        self.str_sets.set('')
        self.str_reps.set('')
        self.str_weight.set('')
        self.str_notes.set('')

    def _clear_cardio(self):
        self.cardio_date.set('')
        self.cardio_exercise.set('')
        self.cardio_duration.set('')
        self.cardio_distance.set('')
        self.cardio_notes.set('')

    def _clear_stretch(self):
        self.stretch_date.set('')
        self.stretch_exercise.set('')
        self.stretch_duration.set('')
        self.stretch_notes.set('')

if __name__ == '__main__':
    app = WorkoutLogger()
    app.mainloop()
