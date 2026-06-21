import tkinter as tk
from home import create_scroll_page, load_image

PRIMARY = "#082b63"
YELLOW = "#f6b800"
WHITE = "#ffffff"
LIGHT = "#f4f7fb"
TEXT = "#333333"


COURSE_DETAILS = {
    "ROBOTICS": {
        "image": "robotics.png",
        "intro": "Learn robotics, automation, AI systems, electronics, sensors, and machine control.",
        "duration": "3 Months - 1 Year",
        "skills": ["Arduino Programming", "Automation", "Electronics", "AI Basics", "Sensor Integration", "Project Development"],
        "careers": ["Robotics Technician", "Automation Assistant", "Embedded Systems Trainee", "STEM Project Developer"]
    },
    "SOFTWARE": {
        "image": "software.png",
        "intro": "Learn software development, programming, databases, web technologies, and app creation.",
        "duration": "3 Months - 1 Year",
        "skills": ["Python", "Web Development", "Database Systems", "App Development", "Software Testing", "Projects"],
        "careers": ["Software Developer", "Python Developer", "Web Developer", "Application Developer"]
    },
    "MULTIMEDIA": {
        "image": "multimedia.png",
        "intro": "Learn graphic design, animation, video editing, VFX, UI design, and creative production.",
        "duration": "3 Months - 1 Year",
        "skills": ["Graphic Design", "Photoshop", "Animation", "Video Editing", "VFX", "3D Modelling"],
        "careers": ["Graphic Designer", "Animator", "Video Editor", "Creative Designer"]
    },
    "DIGITAL MARKETING": {
        "image": "software.png",
        "intro": "Learn SEO, online branding, social media marketing, and digital growth strategies.",
        "duration": "3 Months - 8 Months",
        "skills": ["SEO", "Social Media Marketing", "Google Ads", "Analytics", "Brand Promotion", "Content Marketing"],
        "careers": ["Digital Marketing Executive", "SEO Analyst", "Marketing Specialist", "Content Strategist"]
    },
    "HARDWARE & NETWORKING": {
        "image": "robotics.png",
        "intro": "Learn computer hardware, networking, troubleshooting, and server concepts.",
        "duration": "3 Months - 1 Year",
        "skills": ["Networking", "Hardware Maintenance", "System Setup", "Router Configuration", "Troubleshooting", "LAN/WAN"],
        "careers": ["Hardware Technician", "IT Support Engineer", "Network Technician", "System Administrator"]
    },
    "CAD": {
        "image": "multimedia.png",
        "intro": "Learn drafting, 2D/3D modelling, engineering design, and architectural tools.",
        "duration": "3 Months - 6 Months",
        "skills": ["AutoCAD", "2D Drafting", "3D Design", "Engineering Drawing", "Architectural Planning", "Technical Documentation"],
        "careers": ["CAD Designer", "Draftsman", "Design Engineer", "Architectural Assistant"]
    },
    "FINANCE & BUSINESS MANAGEMENT": {
        "image": "software.png",
        "intro": "Learn accounting, business management, office automation, GST, and finance tools.",
        "duration": "3 Months - 8 Months",
        "skills": ["Accounting Basics", "Tally", "GST Basics", "MS Office", "Business Communication", "Financial Reports"],
        "careers": ["Accounts Assistant", "Office Executive", "Finance Assistant", "Business Support Executive"]
    },
    "INTERNATIONAL CERTIFICATIONS": {
        "image": "multimedia.png",
        "intro": "Prepare for professional certifications that improve your global career opportunities.",
        "duration": "2 Months - 6 Months",
        "skills": ["Exam Preparation", "Professional Tools", "Career-Oriented Skills", "Practical Assessment", "Certification Practice", "Interview Readiness"],
        "careers": ["Certified IT Professional", "Technical Assistant", "Office Professional", "Career Trainee"]
    }
}


def add_footer(page):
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


def show_course_detail(content_frame, clear_page, course_name):
    clear_page()

    from contact import show_contact
    from centres import show_centres

    if course_name not in COURSE_DETAILS:
        course_name = "SOFTWARE"

    page = create_scroll_page(content_frame)
    data = COURSE_DETAILS[course_name]

    banner = tk.Frame(page, bg=PRIMARY, height=250)
    banner.pack(fill="x")
    banner.pack_propagate(False)

    tk.Label(
        banner,
        text=course_name,
        bg=PRIMARY,
        fg=WHITE,
        font=("Arial", 38, "bold")
    ).pack(pady=(65, 10))

    tk.Label(
        banner,
        text=data["intro"],
        bg=PRIMARY,
        fg="#dce7ff",
        font=("Arial", 13),
        wraplength=900,
        justify="center"
    ).pack()

    main = tk.Frame(page, bg=WHITE)
    main.pack(fill="x", padx=55, pady=40)

    left = tk.Frame(main, bg=WHITE)
    left.pack(side="left", padx=25, pady=25)

    right = tk.Frame(main, bg=WHITE)
    right.pack(side="left", fill="both", expand=True, padx=25, pady=25)

    image = load_image(data["image"], (420, 260))

    if image:
        img_label = tk.Label(left, image=image, bg=WHITE)
        img_label.image = image
        img_label.pack()
    else:
        placeholder = tk.Frame(left, bg="#d9e4ff", width=420, height=260)
        placeholder.pack()
        placeholder.pack_propagate(False)

        tk.Label(
            placeholder,
            text=data["image"],
            bg="#d9e4ff",
            fg=PRIMARY,
            font=("Arial", 15, "bold")
        ).pack(expand=True)

    tk.Label(
        right,
        text="Course Overview",
        bg=WHITE,
        fg=YELLOW,
        font=("Arial", 15, "bold")
    ).pack(anchor="w")

    tk.Label(
        right,
        text=data["intro"],
        bg=WHITE,
        fg=TEXT,
        font=("Arial", 12),
        wraplength=550,
        justify="left"
    ).pack(anchor="w", pady=10)

    tk.Label(
        right,
        text=f"Duration : {data['duration']}",
        bg=WHITE,
        fg=PRIMARY,
        font=("Arial", 12, "bold")
    ).pack(anchor="w", pady=10)

    button_frame = tk.Frame(right, bg=WHITE)
    button_frame.pack(anchor="w", pady=15)

    tk.Button(
        button_frame,
        text="Enquire Now",
        bg=YELLOW,
        fg="black",
        font=("Arial", 11, "bold"),
        bd=0,
        padx=22,
        pady=10,
        cursor="hand2",
        command=lambda: show_contact(content_frame, clear_page)
    ).pack(side="left", padx=(0, 10))

    tk.Button(
        button_frame,
        text="Find Centre",
        bg=WHITE,
        fg=PRIMARY,
        font=("Arial", 11, "bold"),
        bd=1,
        padx=22,
        pady=9,
        cursor="hand2",
        command=lambda: show_centres(content_frame, clear_page)
    ).pack(side="left", padx=(0, 10))

    tk.Button(
        button_frame,
        text="Back To Courses",
        bg=PRIMARY,
        fg=WHITE,
        font=("Arial", 11, "bold"),
        bd=0,
        padx=22,
        pady=10,
        cursor="hand2",
        command=lambda: show_courses(content_frame, clear_page)
    ).pack(side="left")

    skills_frame = tk.Frame(page, bg=LIGHT)
    skills_frame.pack(fill="x", padx=55, pady=20)

    learn_box = tk.Frame(skills_frame, bg=WHITE)
    learn_box.pack(side="left", expand=True, fill="both", padx=10)

    career_box = tk.Frame(skills_frame, bg=WHITE)
    career_box.pack(side="left", expand=True, fill="both", padx=10)

    tk.Label(
        learn_box,
        text="What You Will Learn",
        bg=WHITE,
        fg=PRIMARY,
        font=("Arial", 22, "bold")
    ).pack(anchor="w", padx=25, pady=(25, 15))

    for skill in data["skills"]:
        tk.Label(
            learn_box,
            text=f"✓  {skill}",
            bg=WHITE,
            fg=TEXT,
            font=("Arial", 12)
        ).pack(anchor="w", padx=25, pady=4)

    tk.Label(
        career_box,
        text="Career Opportunities",
        bg=WHITE,
        fg=PRIMARY,
        font=("Arial", 22, "bold")
    ).pack(anchor="w", padx=25, pady=(25, 15))

    for career in data["careers"]:
        tk.Label(
            career_box,
            text=f"•  {career}",
            bg=WHITE,
            fg=TEXT,
            font=("Arial", 12)
        ).pack(anchor="w", padx=25, pady=4)

    centre_box = tk.Frame(page, bg=WHITE)
    centre_box.pack(fill="x", padx=55, pady=25)

    tk.Label(
        centre_box,
        text="Available at G-TEC Centres",
        bg=WHITE,
        fg=PRIMARY,
        font=("Arial", 24, "bold")
    ).pack(anchor="w", padx=35, pady=(25, 10))

    tk.Label(
        centre_box,
        text=(
            "This course may be available at multiple G-TEC centres. "
            "Use the Centre Locator to find the nearest training centre."
        ),
        bg=WHITE,
        fg=TEXT,
        font=("Arial", 12),
        wraplength=900,
        justify="left"
    ).pack(anchor="w", padx=35)

    tk.Button(
        centre_box,
        text="Find Centre",
        bg=YELLOW,
        fg="black",
        font=("Arial", 11, "bold"),
        bd=0,
        padx=25,
        pady=10,
        cursor="hand2",
        command=lambda: show_centres(content_frame, clear_page)
    ).pack(anchor="w", padx=35, pady=20)

    enquiry = tk.Frame(page, bg=YELLOW, height=120)
    enquiry.pack(fill="x", padx=55, pady=40)
    enquiry.pack_propagate(False)

    tk.Label(
        enquiry,
        text=f"Interested in {course_name}?",
        bg=YELLOW,
        fg=PRIMARY,
        font=("Arial", 25, "bold")
    ).pack(side="left", padx=45)

    tk.Button(
        enquiry,
        text="Enquire Now",
        bg=PRIMARY,
        fg=WHITE,
        font=("Arial", 12, "bold"),
        bd=0,
        padx=30,
        pady=12,
        cursor="hand2",
        command=lambda: show_contact(content_frame, clear_page)
    ).pack(side="right", padx=45)

    tk.Button(
        enquiry,
        text="Find Centre",
        bg=WHITE,
        fg=PRIMARY,
        font=("Arial", 12, "bold"),
        bd=0,
        padx=25,
        pady=12,
        cursor="hand2",
        command=lambda: show_centres(content_frame, clear_page)
    ).pack(side="right", padx=(0, 15))

    add_footer(page)


def show_courses(content_frame, clear_page):
    clear_page()

    from contact import show_contact
    from centres import show_centres

    page = create_scroll_page(content_frame)

    banner = tk.Frame(page, bg=PRIMARY, height=250)
    banner.pack(fill="x")
    banner.pack_propagate(False)

    tk.Label(
        banner,
        text="Courses",
        bg=PRIMARY,
        fg=WHITE,
        font=("Arial", 38, "bold")
    ).pack(pady=(68, 10))

    tk.Label(
        banner,
        text="Get job-ready with hands-on training and professional certifications",
        bg=PRIMARY,
        fg="#dce7ff",
        font=("Arial", 13),
        wraplength=900,
        justify="center"
    ).pack()

    tk.Label(
        page,
        text="Courses",
        bg=LIGHT,
        fg=YELLOW,
        font=("Arial", 14, "bold")
    ).pack(pady=(45, 5))

    tk.Label(
        page,
        text="Build practical skills for your future career",
        bg=LIGHT,
        fg=PRIMARY,
        font=("Arial", 30, "bold"),
        wraplength=900,
        justify="center"
    ).pack()

    tk.Label(
        page,
        text=(
            "Choose from technology, design, business, certification, "
            "hardware, networking, and professional skill programs."
        ),
        bg=LIGHT,
        fg=TEXT,
        font=("Arial", 13),
        wraplength=850,
        justify="center"
    ).pack(pady=12)

    grid = tk.Frame(page, bg=LIGHT)
    grid.pack(fill="x", padx=45, pady=35)

    for index, (course_name, data) in enumerate(COURSE_DETAILS.items()):
        card = tk.Frame(grid, bg=WHITE, height=395)
        card.grid(row=index // 3, column=index % 3, padx=16, pady=16, sticky="nsew")
        card.grid_propagate(False)

        image = load_image(data["image"], (320, 170))

        if image:
            img_label = tk.Label(card, image=image, bg=WHITE)
            img_label.image = image
            img_label.pack(fill="x")
        else:
            placeholder = tk.Frame(card, bg="#d9e4ff", height=170)
            placeholder.pack(fill="x")

            tk.Label(
                placeholder,
                text=data["image"],
                bg="#d9e4ff",
                fg=PRIMARY,
                font=("Arial", 12, "bold")
            ).pack(expand=True)

        tk.Label(
            card,
            text=course_name,
            bg=WHITE,
            fg=PRIMARY,
            font=("Arial", 15, "bold"),
            wraplength=270,
            justify="left"
        ).pack(anchor="w", padx=20, pady=(18, 8))

        tk.Label(
            card,
            text=data["intro"],
            bg=WHITE,
            fg=TEXT,
            font=("Arial", 10),
            wraplength=270,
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
            command=lambda name=course_name: show_course_detail(
                content_frame,
                clear_page,
                name
            )
        ).pack(anchor="w", padx=20, pady=20)

    for col in range(3):
        grid.grid_columnconfigure(col, weight=1)

    certification = tk.Frame(page, bg=WHITE)
    certification.pack(fill="x", padx=55, pady=35)

    tk.Label(
        certification,
        text="Training & Certifications",
        bg=WHITE,
        fg=YELLOW,
        font=("Arial", 14, "bold")
    ).pack(anchor="w", padx=35, pady=(32, 5))

    tk.Label(
        certification,
        text="Professional courses designed for career growth",
        bg=WHITE,
        fg=PRIMARY,
        font=("Arial", 25, "bold"),
        wraplength=950,
        justify="left"
    ).pack(anchor="w", padx=35)

    tk.Label(
        certification,
        text=(
            "Our programs focus on practical training, updated tools, certification-oriented learning, "
            "and skills that help students and professionals grow in their careers."
        ),
        bg=WHITE,
        fg=TEXT,
        font=("Arial", 13),
        wraplength=950,
        justify="left"
    ).pack(anchor="w", padx=35, pady=(18, 18))

    cert_points = [
        "Job-focused syllabus",
        "Practical project training",
        "Updated software tools",
        "Professional certification support",
        "Beginner to advanced levels",
        "Experienced trainers"
    ]

    points_frame = tk.Frame(certification, bg=WHITE)
    points_frame.pack(anchor="w", padx=35, pady=(0, 28))

    for i, point in enumerate(cert_points):
        item = tk.Frame(points_frame, bg=WHITE)
        item.grid(row=i // 2, column=i % 2, sticky="w", padx=25, pady=6)

        tk.Label(
            item,
            text="✓",
            bg=WHITE,
            fg=YELLOW,
            font=("Arial", 15, "bold")
        ).pack(side="left")

        tk.Label(
            item,
            text=point,
            bg=WHITE,
            fg=TEXT,
            font=("Arial", 12)
        ).pack(side="left", padx=8)

    centre_box = tk.Frame(page, bg=WHITE)
    centre_box.pack(fill="x", padx=55, pady=25)

    tk.Label(
        centre_box,
        text="Find Course Availability",
        bg=WHITE,
        fg=PRIMARY,
        font=("Arial", 24, "bold")
    ).pack(anchor="w", padx=35, pady=(25, 10))

    tk.Label(
        centre_box,
        text=(
            "Courses may be available at different G-TEC centres. "
            "Use the Centre Locator to find the nearest branch and contact them directly."
        ),
        bg=WHITE,
        fg=TEXT,
        font=("Arial", 12),
        wraplength=900,
        justify="left"
    ).pack(anchor="w", padx=35)

    tk.Button(
        centre_box,
        text="Find Centre",
        bg=YELLOW,
        fg="black",
        font=("Arial", 11, "bold"),
        bd=0,
        padx=25,
        pady=10,
        cursor="hand2",
        command=lambda: show_centres(content_frame, clear_page)
    ).pack(anchor="w", padx=35, pady=20)

    enquiry = tk.Frame(page, bg=YELLOW, height=115)
    enquiry.pack(fill="x", padx=55, pady=35)
    enquiry.pack_propagate(False)

    tk.Label(
        enquiry,
        text="Need help choosing a course or centre?",
        bg=YELLOW,
        fg=PRIMARY,
        font=("Arial", 24, "bold")
    ).pack(side="left", padx=45)

    tk.Button(
        enquiry,
        text="Contact Us",
        bg=PRIMARY,
        fg=WHITE,
        font=("Arial", 12, "bold"),
        bd=0,
        padx=30,
        pady=12,
        cursor="hand2",
        command=lambda: show_contact(content_frame, clear_page)
    ).pack(side="right", padx=45)

    tk.Button(
        enquiry,
        text="Find Centre",
        bg=WHITE,
        fg=PRIMARY,
        font=("Arial", 12, "bold"),
        bd=0,
        padx=25,
        pady=12,
        cursor="hand2",
        command=lambda: show_centres(content_frame, clear_page)
    ).pack(side="right", padx=(0, 15))

    add_footer(page)