import tkinter as tk
from home import create_scroll_page

PRIMARY = "#082b63"
YELLOW = "#f6b800"
WHITE = "#ffffff"
LIGHT = "#f4f7fb"
TEXT = "#333333"


def show_about(content_frame, clear_page):
    clear_page()

    from centres import show_centres

    page = create_scroll_page(content_frame)

    # ================= BANNER =================
    banner = tk.Frame(page, bg=PRIMARY, height=250)
    banner.pack(fill="x")
    banner.pack_propagate(False)

    tk.Label(
        banner,
        text="Profile",
        bg=PRIMARY,
        fg=WHITE,
        font=("Arial", 38, "bold")
    ).pack(pady=(68, 10))

    tk.Label(
        banner,
        text="A Global Network of Excellence in Education, Skills, and Career Development",
        bg=PRIMARY,
        fg="#dce7ff",
        font=("Arial", 13),
        wraplength=900,
        justify="center"
    ).pack()

    # ================= ABOUT INTRO =================
    intro = tk.Frame(page, bg=WHITE)
    intro.pack(fill="x", padx=55, pady=40)

    tk.Label(
        intro,
        text="About Us",
        bg=WHITE,
        fg=YELLOW,
        font=("Arial", 14, "bold")
    ).pack(anchor="w", padx=35, pady=(32, 5))

    tk.Label(
        intro,
        text="We Stay Special",
        bg=WHITE,
        fg=PRIMARY,
        font=("Arial", 31, "bold")
    ).pack(anchor="w", padx=35)

    tk.Label(
        intro,
        text=(
            "G-TEC Education is a global education and skill development institution "
            "focused on IT education, vocational training, professional certifications, "
            "and career development. It helps students and professionals gain practical "
            "skills through job-focused programs and industry-relevant training."
        ),
        bg=WHITE,
        fg=TEXT,
        font=("Arial", 13),
        wraplength=1000,
        justify="left"
    ).pack(anchor="w", padx=35, pady=(18, 32))

    # ================= VISION MISSION VALUES =================
    vm_frame = tk.Frame(page, bg=LIGHT)
    vm_frame.pack(fill="x", padx=45, pady=10)

    vm_data = [
        (
            "Our Vision",
            "To become a globally trusted education network that builds skilled professionals for the future."
        ),
        (
            "Our Mission",
            "To provide practical, affordable, and quality training through updated courses and expert guidance."
        ),
        (
            "Our Values",
            "Innovation, quality, trust, accessibility, career growth, and learner-focused education."
        )
    ]

    for title, desc in vm_data:
        card = tk.Frame(vm_frame, bg=WHITE, height=175)
        card.pack(side="left", expand=True, fill="both", padx=12)
        card.pack_propagate(False)

        tk.Label(
            card,
            text=title,
            bg=WHITE,
            fg=PRIMARY,
            font=("Arial", 19, "bold")
        ).pack(anchor="w", padx=25, pady=(26, 10))

        tk.Label(
            card,
            text=desc,
            bg=WHITE,
            fg=TEXT,
            font=("Arial", 11),
            wraplength=300,
            justify="left"
        ).pack(anchor="w", padx=25)

    # ================= STATS =================
    stats_section = tk.Frame(page, bg=PRIMARY)
    stats_section.pack(fill="x", pady=50)

    tk.Label(
        stats_section,
        text="Our Global Strength",
        bg=PRIMARY,
        fg=WHITE,
        font=("Arial", 28, "bold")
    ).pack(pady=(38, 5))

    tk.Label(
        stats_section,
        text="Trusted by learners, trainers, centres, and institutions worldwide",
        bg=PRIMARY,
        fg="#dce7ff",
        font=("Arial", 13),
        wraplength=900,
        justify="center"
    ).pack()

    stats = tk.Frame(stats_section, bg=PRIMARY)
    stats.pack(fill="x", padx=45, pady=32)

    stat_data = [
        ("25+", "Years of Legacy"),
        ("100+", "Affiliations"),
        ("5000+", "Teachers"),
        ("3200K+", "Students"),
        ("334+", "Centres"),
        ("23+", "Countries"),
    ]

    for value, title in stat_data:
        box = tk.Frame(stats, bg=WHITE, height=125)
        box.pack(side="left", expand=True, fill="x", padx=6)
        box.pack_propagate(False)

        tk.Label(
            box,
            text=value,
            bg=WHITE,
            fg=YELLOW,
            font=("Arial", 23, "bold")
        ).pack(pady=(22, 5))

        tk.Label(
            box,
            text=title,
            bg=WHITE,
            fg=PRIMARY,
            font=("Arial", 9, "bold")
        ).pack()

    # ================= CENTRE LOCATOR CTA =================
    centre_cta = tk.Frame(page, bg=WHITE)
    centre_cta.pack(fill="x", padx=55, pady=25)

    tk.Label(
        centre_cta,
        text="G-TEC Centre Network",
        bg=WHITE,
        fg=YELLOW,
        font=("Arial", 14, "bold")
    ).pack(anchor="w", padx=35, pady=(30, 5))

    tk.Label(
        centre_cta,
        text="Find a G-TEC centre near you",
        bg=WHITE,
        fg=PRIMARY,
        font=("Arial", 25, "bold"),
        wraplength=950,
        justify="left"
    ).pack(anchor="w", padx=35)

    tk.Label(
        centre_cta,
        text=(
            "G-TEC operates through a wide network of centres. "
            "Use the Centre Locator to search centres by country, state, district, or location."
        ),
        bg=WHITE,
        fg=TEXT,
        font=("Arial", 13),
        wraplength=1000,
        justify="left"
    ).pack(anchor="w", padx=35, pady=(18, 20))

    tk.Button(
        centre_cta,
        text="Open Centre Locator",
        bg=YELLOW,
        fg="black",
        font=("Arial", 11, "bold"),
        bd=0,
        padx=25,
        pady=10,
        cursor="hand2",
        command=lambda: show_centres(content_frame, clear_page)
    ).pack(anchor="w", padx=35, pady=(0, 30))

    # ================= WHY CHOOSE =================
    why = tk.Frame(page, bg=WHITE)
    why.pack(fill="x", padx=55, pady=10)

    tk.Label(
        why,
        text="Why Choose G-TEC?",
        bg=WHITE,
        fg=YELLOW,
        font=("Arial", 14, "bold")
    ).pack(anchor="w", padx=35, pady=(32, 5))

    tk.Label(
        why,
        text="Quality training designed for real careers",
        bg=WHITE,
        fg=PRIMARY,
        font=("Arial", 28, "bold"),
        wraplength=950,
        justify="left"
    ).pack(anchor="w", padx=35)

    points = [
        "Industry-relevant curriculum",
        "Internationally valued certifications",
        "Practical project-based learning",
        "Experienced trainers",
        "Career-focused skill development",
        "Global education network",
        "Centre-based practical support",
        "Training and certification guidance"
    ]

    points_frame = tk.Frame(why, bg=WHITE)
    points_frame.pack(fill="x", padx=35, pady=25)

    for i, point in enumerate(points):
        item = tk.Frame(points_frame, bg=WHITE)
        item.grid(row=i // 2, column=i % 2, sticky="w", padx=30, pady=10)

        tk.Label(
            item,
            text="✓",
            bg=WHITE,
            fg=YELLOW,
            font=("Arial", 16, "bold")
        ).pack(side="left")

        tk.Label(
            item,
            text=point,
            bg=WHITE,
            fg=TEXT,
            font=("Arial", 12),
            wraplength=350,
            justify="left"
        ).pack(side="left", padx=10)

    # ================= GLOBAL PRESENCE =================
    presence = tk.Frame(page, bg=LIGHT)
    presence.pack(fill="x", padx=55, pady=40)

    tk.Label(
        presence,
        text="Our Presence Around the World",
        bg=LIGHT,
        fg=YELLOW,
        font=("Arial", 14, "bold")
    ).pack(pady=(28, 5))

    tk.Label(
        presence,
        text="Proud to deliver excellence worldwide",
        bg=LIGHT,
        fg=PRIMARY,
        font=("Arial", 28, "bold"),
        wraplength=900,
        justify="center"
    ).pack()

    countries = (
        "Africa   |   Australia   |   Bahrain   |   Egypt   |   Ghana   |   India   |   Iran\n"
        "Kenya   |   Kuwait   |   Malaysia   |   Mexico   |   Oman   |   Philippines   |   Qatar\n"
        "Saudi Arabia   |   Singapore   |   Sri Lanka   |   Tanzania   |   UAE   |   UK   |   USA   |   Zambia"
    )

    tk.Label(
        presence,
        text=countries,
        bg=WHITE,
        fg=TEXT,
        font=("Arial", 12),
        wraplength=950,
        justify="center",
        padx=35,
        pady=32
    ).pack(padx=35, pady=28, fill="x")

    tk.Button(
        presence,
        text="View Centres",
        bg=PRIMARY,
        fg=WHITE,
        font=("Arial", 11, "bold"),
        bd=0,
        padx=25,
        pady=10,
        cursor="hand2",
        command=lambda: show_centres(content_frame, clear_page)
    ).pack(pady=(0, 30))

    # ================= EXTRA PROFILE SECTION =================
    profile = tk.Frame(page, bg=WHITE)
    profile.pack(fill="x", padx=55, pady=35)

    tk.Label(
        profile,
        text="What Makes Us Different",
        bg=WHITE,
        fg=YELLOW,
        font=("Arial", 14, "bold")
    ).pack(anchor="w", padx=35, pady=(32, 5))

    tk.Label(
        profile,
        text="Learning that connects education with employability",
        bg=WHITE,
        fg=PRIMARY,
        font=("Arial", 25, "bold"),
        wraplength=950,
        justify="left"
    ).pack(anchor="w", padx=35)

    tk.Label(
        profile,
        text=(
            "The focus is not only on theory, but also on practice, projects, "
            "software tools, certifications, and real-world career preparation. "
            "This makes the learning experience more useful for students, job seekers, "
            "and working professionals."
        ),
        bg=WHITE,
        fg=TEXT,
        font=("Arial", 13),
        wraplength=1000,
        justify="left"
    ).pack(anchor="w", padx=35, pady=(18, 32))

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