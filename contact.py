import tkinter as tk
from tkinter import messagebox
from home import create_scroll_page

PRIMARY = "#082b63"
YELLOW = "#f6b800"
WHITE = "#ffffff"
LIGHT = "#f4f7fb"
TEXT = "#333333"


def show_contact(content_frame, clear_page):
    clear_page()

    from centres import show_centres

    page = create_scroll_page(content_frame)

    # ================= BANNER =================
    banner = tk.Frame(page, bg=PRIMARY, height=250)
    banner.pack(fill="x")
    banner.pack_propagate(False)

    tk.Label(
        banner,
        text="Contact Us",
        bg=PRIMARY,
        fg=WHITE,
        font=("Arial", 38, "bold")
    ).pack(pady=(68, 10))

    tk.Label(
        banner,
        text="Connect with us for courses, certifications, admissions and career guidance",
        bg=PRIMARY,
        fg="#dce7ff",
        font=("Arial", 13),
        wraplength=900,
        justify="center"
    ).pack()

    # ================= MAIN SECTION =================
    main = tk.Frame(page, bg=LIGHT)
    main.pack(fill="x", padx=45, pady=45)

    info_card = tk.Frame(main, bg=WHITE)
    info_card.pack(side="left", fill="both", expand=True, padx=20)

    form_card = tk.Frame(main, bg=WHITE)
    form_card.pack(side="left", fill="both", expand=True, padx=20)

    # ================= INFO CARD =================
    tk.Label(
        info_card,
        text="Connect With Us",
        bg=WHITE,
        fg=PRIMARY,
        font=("Arial", 24, "bold")
    ).pack(anchor="w", padx=35, pady=(35, 20))

    contact_info = [
        ("Address", "House of G-TEC, Indus Avenue,\nCalicut - 673002, India"),
        ("Phone", "+91 495 4088333\n+91 9526993944"),
        ("Email", "info@gteceducation.com"),
        ("Working Hours", "Monday - Saturday\n9:00 AM - 6:00 PM"),
    ]

    for title, value in contact_info:
        tk.Label(
            info_card,
            text=title,
            bg=WHITE,
            fg=YELLOW,
            font=("Arial", 12, "bold")
        ).pack(anchor="w", padx=35, pady=(10, 3))

        tk.Label(
            info_card,
            text=value,
            bg=WHITE,
            fg=TEXT,
            font=("Arial", 11),
            justify="left"
        ).pack(anchor="w", padx=35)

    # ================= FORM =================
    tk.Label(
        form_card,
        text="Quick Enquiry",
        bg=WHITE,
        fg=PRIMARY,
        font=("Arial", 24, "bold")
    ).pack(pady=(35, 20))

    def create_entry(parent, placeholder):
        entry = tk.Entry(
            parent,
            font=("Arial", 12),
            relief="solid",
            bd=1,
            width=35
        )
        entry.pack(pady=8, ipady=8)
        entry.insert(0, placeholder)

        def focus_in(event):
            if entry.get() == placeholder:
                entry.delete(0, tk.END)

        def focus_out(event):
            if entry.get().strip() == "":
                entry.insert(0, placeholder)

        entry.bind("<FocusIn>", focus_in)
        entry.bind("<FocusOut>", focus_out)

        return entry

    name_entry = create_entry(form_card, "Name")
    phone_entry = create_entry(form_card, "Phone")
    email_entry = create_entry(form_card, "Email")
    course_entry = create_entry(form_card, "Course Interested")

    message_box = tk.Text(
        form_card,
        width=35,
        height=5,
        font=("Arial", 12),
        relief="solid",
        bd=1
    )
    message_box.pack(pady=8)
    message_box.insert("1.0", "Message")

    def clear_message(event):
        if message_box.get("1.0", "end-1c") == "Message":
            message_box.delete("1.0", tk.END)

    def restore_message(event):
        if message_box.get("1.0", "end-1c").strip() == "":
            message_box.insert("1.0", "Message")

    message_box.bind("<FocusIn>", clear_message)
    message_box.bind("<FocusOut>", restore_message)

    def reset_form():
        name_entry.delete(0, tk.END)
        phone_entry.delete(0, tk.END)
        email_entry.delete(0, tk.END)
        course_entry.delete(0, tk.END)
        message_box.delete("1.0", tk.END)

        name_entry.insert(0, "Name")
        phone_entry.insert(0, "Phone")
        email_entry.insert(0, "Email")
        course_entry.insert(0, "Course Interested")
        message_box.insert("1.0", "Message")

    def submit_form():
        name = name_entry.get().strip()
        phone = phone_entry.get().strip()
        email = email_entry.get().strip()
        course = course_entry.get().strip()
        message = message_box.get("1.0", "end-1c").strip()

        cleaned_phone = phone.replace(" ", "").replace("+", "")

        if name in ("", "Name"):
            messagebox.showwarning("Missing Information", "Please enter your name.")
            return

        if phone in ("", "Phone") or not cleaned_phone.isdigit():
            messagebox.showwarning("Invalid Phone", "Please enter a valid phone number.")
            return

        if email in ("", "Email") or "@" not in email or "." not in email:
            messagebox.showwarning("Invalid Email", "Please enter a valid email address.")
            return

        if course in ("", "Course Interested"):
            messagebox.showwarning("Missing Information", "Please enter a course.")
            return

        if message in ("", "Message"):
            messagebox.showwarning("Missing Information", "Please enter your message.")
            return

        messagebox.showinfo(
            "Enquiry Submitted",
            f"Thank you {name}.\n\nYour enquiry for {course} has been submitted successfully."
        )

        reset_form()

    tk.Button(
        form_card,
        text="Submit Enquiry",
        bg=YELLOW,
        fg="black",
        font=("Arial", 12, "bold"),
        bd=0,
        padx=30,
        pady=10,
        cursor="hand2",
        command=submit_form
    ).pack(pady=20)

    # ================= CENTRE LOCATOR =================
    centre_box = tk.Frame(page, bg=WHITE)
    centre_box.pack(fill="x", padx=55, pady=20)

    tk.Label(
        centre_box,
        text="Looking for a Nearby Centre?",
        bg=WHITE,
        fg=PRIMARY,
        font=("Arial", 24, "bold")
    ).pack(anchor="w", padx=35, pady=(30, 10))

    tk.Label(
        centre_box,
        text=(
            "Find the nearest G-TEC centre using our Centre Locator. "
            "Search by country, state, district, or location."
        ),
        bg=WHITE,
        fg=TEXT,
        font=("Arial", 12),
        wraplength=900,
        justify="left"
    ).pack(anchor="w", padx=35)

    tk.Button(
        centre_box,
        text="Open Centre Locator",
        bg=YELLOW,
        fg="black",
        font=("Arial", 11, "bold"),
        bd=0,
        padx=25,
        pady=10,
        cursor="hand2",
        command=lambda: show_centres(content_frame, clear_page)
    ).pack(anchor="w", padx=35, pady=20)

    # ================= MAP SECTION =================
    map_section = tk.Frame(page, bg=WHITE)
    map_section.pack(fill="x", padx=55, pady=35)

    tk.Label(
        map_section,
        text="Find Us",
        bg=WHITE,
        fg=YELLOW,
        font=("Arial", 14, "bold")
    ).pack(pady=(30, 5))

    tk.Label(
        map_section,
        text="Our Head Office Location",
        bg=WHITE,
        fg=PRIMARY,
        font=("Arial", 26, "bold")
    ).pack()

    map_placeholder = tk.Frame(
        map_section,
        bg="#d9e4ff",
        height=260
    )
    map_placeholder.pack(fill="x", padx=35, pady=25)
    map_placeholder.pack_propagate(False)

    tk.Label(
        map_placeholder,
        text="Map Area\n(Add location image or map screenshot later)",
        bg="#d9e4ff",
        fg=PRIMARY,
        font=("Arial", 18, "bold")
    ).pack(expand=True)

    # ================= CTA =================
    cta = tk.Frame(page, bg=YELLOW, height=120)
    cta.pack(fill="x", padx=55, pady=35)
    cta.pack_propagate(False)

    tk.Label(
        cta,
        text="Ready to start your learning journey with G-TEC?",
        bg=YELLOW,
        fg=PRIMARY,
        font=("Arial", 24, "bold")
    ).pack(side="left", padx=40)

    tk.Button(
        cta,
        text="Find Centre",
        bg=WHITE,
        fg=PRIMARY,
        font=("Arial", 12, "bold"),
        bd=0,
        padx=25,
        pady=10,
        cursor="hand2",
        command=lambda: show_centres(content_frame, clear_page)
    ).pack(side="right", padx=(0, 15))

    tk.Button(
        cta,
        text="Submit Enquiry",
        bg=PRIMARY,
        fg=WHITE,
        font=("Arial", 12, "bold"),
        bd=0,
        padx=25,
        pady=10,
        cursor="hand2",
        command=submit_form
    ).pack(side="right", padx=40)

    # ================= FOOTER =================
    footer = tk.Frame(page, bg=PRIMARY)
    footer.pack(fill="x", pady=(40, 0))

    tk.Label(
        footer,
        text="G-TEC EDUCATION",
        bg=PRIMARY,
        fg=WHITE,
        font=("Arial", 25, "bold")
    ).pack(pady=(32, 8))

    tk.Label(
        footer,
        text="Making Professionals Globally",
        bg=PRIMARY,
        fg=YELLOW,
        font=("Arial", 14, "bold")
    ).pack()

    tk.Label(
        footer,
        text=(
            "House of G-TEC, Indus Avenue, Calicut - 673002, India\n"
            "+91 495 4088333  |  info@gteceducation.com"
        ),
        bg=PRIMARY,
        fg="#dce7ff",
        font=("Arial", 10),
        justify="center"
    ).pack(pady=(18, 32))