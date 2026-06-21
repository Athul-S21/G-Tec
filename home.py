import tkinter as tk
from PIL import Image, ImageTk
import os

PRIMARY = "#082b63"
YELLOW = "#f6b800"
LIGHT = "#f4f7fb"
WHITE = "#ffffff"
TEXT = "#333333"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")

IMAGE_CACHE = {}


def load_image(filename, size):
    key = f"{filename}_{size}"
    if key in IMAGE_CACHE:
        return IMAGE_CACHE[key]

    path = os.path.join(ASSETS_DIR, filename)

    try:
        img = Image.open(path)
        img = img.resize(size)
        photo = ImageTk.PhotoImage(img)
        IMAGE_CACHE[key] = photo
        return photo
    except:
        return None


def create_scroll_page(parent):
    canvas = tk.Canvas(parent, bg=LIGHT, highlightthickness=0)
    scrollbar = tk.Scrollbar(parent, orient="vertical", command=canvas.yview)

    page = tk.Frame(canvas, bg=LIGHT)
    page_window = canvas.create_window((0, 0), window=page, anchor="nw")

    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.grid(row=0, column=0, sticky="nsew")
    scrollbar.grid(row=0, column=1, sticky="ns")

    parent.grid_rowconfigure(0, weight=1)
    parent.grid_columnconfigure(0, weight=1)

    def update_scroll(event=None):
        canvas.configure(scrollregion=canvas.bbox("all"))
        canvas.itemconfig(page_window, width=canvas.winfo_width())

    page.bind("<Configure>", update_scroll)
    canvas.bind("<Configure>", update_scroll)

    def scroll(event):
        if event.num == 4:
            canvas.yview_scroll(-1, "units")
        elif event.num == 5:
            canvas.yview_scroll(1, "units")
        else:
            canvas.yview_scroll(-1 if event.delta > 0 else 1, "units")

    canvas.bind_all("<MouseWheel>", scroll)
    canvas.bind_all("<Button-4>", scroll)
    canvas.bind_all("<Button-5>", scroll)

    return page


def show_home(content_frame, clear_page):
    clear_page()

    from courses import show_courses, show_course_detail
    from about import show_about
    from contact import show_contact
    from centres import show_centres

    page = create_scroll_page(content_frame)

    # ================= HERO =================
    hero = tk.Frame(page, bg=PRIMARY)
    hero.pack(fill="x")

    left = tk.Frame(hero, bg=PRIMARY)
    left.pack(side="left", fill="both", expand=True, padx=60, pady=55)

    tk.Label(
        left,
        text="A Global Network of Excellence\nin Education, Skills, and\nCareer Development",
        bg=PRIMARY,
        fg=WHITE,
        font=("Arial", 32, "bold"),
        justify="left"
    ).pack(anchor="w", pady=(15, 18))

    tk.Label(
        left,
        text=(
            "Making Professionals Globally through industry-aligned courses,\n"
            "international certifications, and expert-led practical training."
        ),
        bg=PRIMARY,
        fg="#dce7ff",
        font=("Arial", 14),
        justify="left",
        wraplength=620
    ).pack(anchor="w")

    hero_buttons = tk.Frame(left, bg=PRIMARY)
    hero_buttons.pack(anchor="w", pady=28)

    tk.Button(
        hero_buttons,
        text="Explore Courses",
        bg=YELLOW,
        fg="black",
        font=("Arial", 12, "bold"),
        bd=0,
        padx=26,
        pady=11,
        cursor="hand2",
        command=lambda: show_courses(content_frame, clear_page)
    ).pack(side="left", padx=(0, 15))

    tk.Button(
        hero_buttons,
        text="Find Centre",
        bg=WHITE,
        fg=PRIMARY,
        font=("Arial", 12, "bold"),
        bd=0,
        padx=26,
        pady=11,
        cursor="hand2",
        command=lambda: show_centres(content_frame, clear_page)
    ).pack(side="left", padx=(0, 15))

    tk.Button(
        hero_buttons,
        text="Quick Enquiry",
        bg=WHITE,
        fg=PRIMARY,
        font=("Arial", 12, "bold"),
        bd=0,
        padx=26,
        pady=11,
        cursor="hand2",
        command=lambda: show_contact(content_frame, clear_page)
    ).pack(side="left")

    right = tk.Frame(hero, bg=PRIMARY)
    right.pack(side="right", fill="both", expand=True, padx=45, pady=45)

    hero_img = load_image("hero.png", (470, 315))

    if hero_img:
        img_label = tk.Label(right, image=hero_img, bg=PRIMARY)
        img_label.image = hero_img
        img_label.pack(expand=True)
    else:
        tk.Label(
            right,
            text="Add hero.png\ninside assets folder",
            bg=PRIMARY,
            fg=WHITE,
            font=("Arial", 20, "bold")
        ).pack(expand=True)

    # ================= FLASH NEWS =================
    flash = tk.Frame(page, bg=YELLOW, height=50)
    flash.pack(fill="x")
    flash.pack_propagate(False)

    tk.Label(
        flash,
        text="Flash News",
        bg=YELLOW,
        fg=PRIMARY,
        font=("Arial", 13, "bold")
    ).pack(side="left", padx=(45, 25))

    tk.Label(
        flash,
        text="Admissions Open  |  New Skill Courses Available  |  International Certifications Available",
        bg=YELLOW,
        fg="black",
        font=("Arial", 11)
    ).pack(side="left")

    # ================= ABOUT PREVIEW =================
    about = tk.Frame(page, bg=WHITE)
    about.pack(fill="x", padx=55, pady=40)

    tk.Label(
        about,
        text="About Us",
        bg=WHITE,
        fg=YELLOW,
        font=("Arial", 14, "bold")
    ).pack(anchor="w", padx=35, pady=(32, 5))

    tk.Label(
        about,
        text="A Global Network of Excellence in Education, Skills, and Career Development",
        bg=WHITE,
        fg=PRIMARY,
        font=("Arial", 25, "bold"),
        wraplength=950,
        justify="left"
    ).pack(anchor="w", padx=35)

    tk.Label(
        about,
        text=(
            "G-TEC Education is a global institution focused on IT education, "
            "skill development, career training, professional certifications, "
            "and job-oriented learning."
        ),
        bg=WHITE,
        fg=TEXT,
        font=("Arial", 13),
        wraplength=980,
        justify="left"
    ).pack(anchor="w", padx=35, pady=(18, 20))

    tk.Button(
        about,
        text="Read More",
        bg=PRIMARY,
        fg=WHITE,
        font=("Arial", 11, "bold"),
        bd=0,
        padx=22,
        pady=9,
        cursor="hand2",
        command=lambda: show_about(content_frame, clear_page)
    ).pack(anchor="w", padx=35, pady=(0, 32))

    # ================= STATS =================
    stats = tk.Frame(page, bg=LIGHT)
    stats.pack(fill="x", padx=45, pady=15)

    stat_data = [
        ("25+", "Years of Legacy"),
        ("100+", "Affiliations"),
        ("5000+", "Teachers"),
        ("334+", "Centres"),
        ("23+", "Countries Served"),
    ]

    for value, title in stat_data:
        box = tk.Frame(stats, bg=WHITE, height=125)
        box.pack(side="left", expand=True, fill="x", padx=8)
        box.pack_propagate(False)

        tk.Label(
            box,
            text=value,
            bg=WHITE,
            fg=YELLOW,
            font=("Arial", 25, "bold")
        ).pack(pady=(22, 5))

        tk.Label(
            box,
            text=title,
            bg=WHITE,
            fg=PRIMARY,
            font=("Arial", 10, "bold")
        ).pack()

    # ================= COURSES =================
    tk.Label(
        page,
        text="Courses",
        bg=LIGHT,
        fg=YELLOW,
        font=("Arial", 15, "bold")
    ).pack(pady=(50, 5))

    tk.Label(
        page,
        text="Get job-ready with hands-on training that builds skills employers value",
        bg=LIGHT,
        fg=PRIMARY,
        font=("Arial", 24, "bold"),
        wraplength=900,
        justify="center"
    ).pack()

    course_grid = tk.Frame(page, bg=LIGHT)
    course_grid.pack(fill="x", padx=45, pady=30)

    featured_courses = [
        ("robotics.png", "ROBOTICS", "Learn smart machines, electronics, AI, automation, and programming."),
        ("software.png", "SOFTWARE", "Learn coding, web development, app creation, databases, and testing."),
        ("multimedia.png", "MULTIMEDIA", "Learn graphic design, animation, video editing, VFX, and 3D modeling."),
    ]

    for image_name, title, description in featured_courses:
        card = tk.Frame(course_grid, bg=WHITE, height=370)
        card.pack(side="left", expand=True, fill="both", padx=14)
        card.pack_propagate(False)

        course_img = load_image(image_name, (320, 170))

        if course_img:
            image_label = tk.Label(card, image=course_img, bg=WHITE)
            image_label.image = course_img
            image_label.pack(fill="x")
        else:
            tk.Frame(card, bg="#d9e4ff", height=170).pack(fill="x")

        tk.Label(
            card,
            text=title,
            bg=WHITE,
            fg=PRIMARY,
            font=("Arial", 15, "bold")
        ).pack(anchor="w", padx=20, pady=(18, 8))

        tk.Label(
            card,
            text=description,
            bg=WHITE,
            fg=TEXT,
            font=("Arial", 10),
            wraplength=260,
            justify="left"
        ).pack(anchor="w", padx=20)

        tk.Button(
            card,
            text="View Details",
            bg=PRIMARY,
            fg=WHITE,
            font=("Arial", 10, "bold"),
            bd=0,
            padx=16,
            pady=7,
            cursor="hand2",
            command=lambda c=title: show_course_detail(content_frame, clear_page, c)
        ).pack(anchor="w", padx=20, pady=20)

    tk.Button(
        page,
        text="View All Courses",
        bg=YELLOW,
        fg="black",
        font=("Arial", 12, "bold"),
        bd=0,
        padx=26,
        pady=11,
        cursor="hand2",
        command=lambda: show_courses(content_frame, clear_page)
    ).pack(pady=(0, 30))

    # ================= TRAINING SECTION =================
    training = tk.Frame(page, bg=WHITE)
    training.pack(fill="x", padx=55, pady=38)

    tk.Label(
        training,
        text="Training & Certifications",
        bg=WHITE,
        fg=YELLOW,
        font=("Arial", 14, "bold")
    ).pack(anchor="w", padx=35, pady=(32, 5))

    tk.Label(
        training,
        text="Professional learning designed for real career growth",
        bg=WHITE,
        fg=PRIMARY,
        font=("Arial", 24, "bold"),
        wraplength=950,
        justify="left"
    ).pack(anchor="w", padx=35)

    points = [
        "Industry-ready syllabus",
        "Practical project training",
        "Certification-oriented learning",
        "Beginner to advanced levels"
    ]

    point_frame = tk.Frame(training, bg=WHITE)
    point_frame.pack(anchor="w", padx=35, pady=20)

    for point in points:
        tk.Label(
            point_frame,
            text=f"✓  {point}",
            bg=WHITE,
            fg=TEXT,
            font=("Arial", 12)
        ).pack(anchor="w", pady=4)

    tk.Button(
        training,
        text="Explore Training",
        bg=PRIMARY,
        fg=WHITE,
        font=("Arial", 11, "bold"),
        bd=0,
        padx=24,
        pady=9,
        cursor="hand2",
        command=lambda: show_courses(content_frame, clear_page)
    ).pack(anchor="w", padx=35, pady=(0, 32))

    # ================= CENTRE LOCATOR =================
    centre_section = tk.Frame(page, bg=WHITE)
    centre_section.pack(fill="x", padx=55, pady=38)

    tk.Label(
        centre_section,
        text="Centre Locator",
        bg=WHITE,
        fg=YELLOW,
        font=("Arial", 14, "bold")
    ).pack(anchor="w", padx=35, pady=(32, 5))

    tk.Label(
        centre_section,
        text="Find your nearest G-TEC training centre",
        bg=WHITE,
        fg=PRIMARY,
        font=("Arial", 24, "bold"),
        wraplength=950,
        justify="left"
    ).pack(anchor="w", padx=35)

    tk.Label(
        centre_section,
        text=(
            "Search G-TEC centres by country, state, district, area, or location. "
            "Use the centre locator to find contact details and address information."
        ),
        bg=WHITE,
        fg=TEXT,
        font=("Arial", 13),
        wraplength=950,
        justify="left"
    ).pack(anchor="w", padx=35, pady=(18, 20))

    tk.Button(
        centre_section,
        text="Find a Centre",
        bg=YELLOW,
        fg="black",
        font=("Arial", 11, "bold"),
        bd=0,
        padx=25,
        pady=10,
        cursor="hand2",
        command=lambda: show_centres(content_frame, clear_page)
    ).pack(anchor="w", padx=35, pady=(0, 32))

    # ================= PRESENCE =================
    presence = tk.Frame(page, bg=WHITE)
    presence.pack(fill="x", padx=55, pady=38)

    tk.Label(
        presence,
        text="Our Presence",
        bg=WHITE,
        fg=YELLOW,
        font=("Arial", 14, "bold")
    ).pack(pady=(32, 5))

    tk.Label(
        presence,
        text="Proud to deliver excellence worldwide",
        bg=WHITE,
        fg=PRIMARY,
        font=("Arial", 24, "bold"),
        wraplength=900,
        justify="center"
    ).pack()

    tk.Label(
        presence,
        text=(
            "Africa  |  Australia  |  Bahrain  |  Egypt  |  Ghana  |  India  |  Iran  |  Kenya  |  Kuwait\n"
            "Malaysia  |  Mexico  |  Oman  |  Philippines  |  Qatar  |  Saudi Arabia  |  Singapore\n"
            "Sri Lanka  |  Tanzania  |  UAE  |  UK  |  USA  |  Zambia"
        ),
        bg=WHITE,
        fg=TEXT,
        font=("Arial", 12),
        justify="center",
        wraplength=1000
    ).pack(pady=(18, 25))

    tk.Button(
        presence,
        text="Know More",
        bg=PRIMARY,
        fg=WHITE,
        font=("Arial", 11, "bold"),
        bd=0,
        padx=24,
        pady=9,
        cursor="hand2",
        command=lambda: show_about(content_frame, clear_page)
    ).pack(pady=(0, 32))

    # ================= LATEST UPDATES =================
    news = tk.Frame(page, bg=LIGHT)
    news.pack(fill="x", padx=55, pady=22)

    tk.Label(
        news,
        text="Latest Updates",
        bg=LIGHT,
        fg=YELLOW,
        font=("Arial", 14, "bold")
    ).pack(pady=(12, 5))

    tk.Label(
        news,
        text="News, training updates, and career opportunities",
        bg=LIGHT,
        fg=PRIMARY,
        font=("Arial", 24, "bold"),
        wraplength=900,
        justify="center"
    ).pack()

    update_frame = tk.Frame(news, bg=LIGHT)
    update_frame.pack(fill="x", pady=18)

    updates = [
        "New technology certification programs launched.",
        "Skill training courses available for students and professionals.",
        "Career-focused learning with practical project experience.",
    ]

    for item in updates:
        card = tk.Frame(update_frame, bg=WHITE, height=140)
        card.pack(side="left", expand=True, fill="both", padx=12)
        card.pack_propagate(False)

        tk.Label(
            card,
            text=item,
            bg=WHITE,
            fg=PRIMARY,
            font=("Arial", 12, "bold"),
            wraplength=280,
            justify="left"
        ).pack(anchor="w", padx=22, pady=(25, 12))

        tk.Button(
            card,
            text="Read More",
            bg=YELLOW,
            fg="black",
            font=("Arial", 9, "bold"),
            bd=0,
            padx=15,
            pady=6,
            cursor="hand2",
            command=lambda: show_about(content_frame, clear_page)
        ).pack(anchor="w", padx=22)

    # ================= QUICK ACCESS =================
    quick = tk.Frame(page, bg=WHITE)
    quick.pack(fill="x", padx=55, pady=32)

    tk.Label(
        quick,
        text="Quick Access",
        bg=WHITE,
        fg=YELLOW,
        font=("Arial", 14, "bold")
    ).pack(pady=(28, 5))

    tk.Label(
        quick,
        text="Explore More",
        bg=WHITE,
        fg=PRIMARY,
        font=("Arial", 25, "bold")
    ).pack()

    button_frame = tk.Frame(quick, bg=WHITE)
    button_frame.pack(pady=28)

    quick_buttons = [
        ("About Us", show_about),
        ("Courses", show_courses),
        ("Centres", show_centres),
        ("Contact", show_contact),
    ]

    for text, func in quick_buttons:
        tk.Button(
            button_frame,
            text=text,
            bg=PRIMARY,
            fg=WHITE,
            font=("Arial", 11, "bold"),
            bd=0,
            padx=25,
            pady=10,
            cursor="hand2",
            command=lambda f=func: f(content_frame, clear_page)
        ).pack(side="left", padx=10)

    # ================= FOOTER =================
    footer = tk.Frame(page, bg=PRIMARY)
    footer.pack(fill="x", pady=(45, 0))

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