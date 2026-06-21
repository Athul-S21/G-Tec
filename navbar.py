import tkinter as tk
from pathlib import Path
from PIL import Image, ImageTk, ImageOps

PRIMARY = "#082b63"
YELLOW = "#f6b800"
WHITE = "#ffffff"
DARK = "#222222"
LIGHT = "#f4f7fb"
TEXT = "#333333"


def create_navbar(parent, content_frame, clear_page):
    from home import show_home
    from about import show_about
    from courses import show_courses, COURSE_DETAILS
    from contact import show_contact
    from centres import show_centres

    top_bar = tk.Frame(parent, bg=PRIMARY, height=36)
    top_bar.pack(fill="x")
    top_bar.pack_propagate(False)

    tk.Label(
        top_bar,
        text="Pay Now  |  Become a Partner",
        bg=PRIMARY,
        fg=WHITE,
        font=("Arial", 10, "bold")
    ).pack(side="left", padx=30)

    tk.Label(
        top_bar,
        text="+91 495 4088333    |    info@gteceducation.com",
        bg=PRIMARY,
        fg=WHITE,
        font=("Arial", 10)
    ).pack(side="right", padx=30)

    navbar = tk.Frame(parent, bg=WHITE, height=92)
    navbar.pack(fill="x")
    navbar.pack_propagate(False)

    logo = tk.Frame(navbar, bg=WHITE)
    logo.pack(side="left", padx=(24, 24), pady=8)

    try:
        base_dir = Path(__file__).resolve().parent
        logo_path = base_dir / "assets" / "logo.png"
        logo_image = Image.open(logo_path).convert("RGBA")

        # Fit the full G-TEC logo neatly inside the navbar.
        logo_image = ImageOps.contain(logo_image, (185, 70), Image.Resampling.LANCZOS)
        logo_photo = ImageTk.PhotoImage(logo_image)

        logo_label = tk.Label(
            logo,
            image=logo_photo,
            bg=WHITE,
            bd=0,
            cursor="hand2"
        )
        logo_label.image = logo_photo
        logo_label.pack(side="left")
        logo_label.bind("<Button-1>", lambda event: show_home(content_frame, clear_page))

    except Exception as e:
        print("Logo Error:", e)
        tk.Label(
            logo,
            text="G-TEC EDUCATION",
            bg=WHITE,
            fg=PRIMARY,
            font=("Arial", 22, "bold")
        ).pack(side="left")

    def open_enquiry():
        show_contact(content_frame, clear_page)

    def create_window_scroll(parent_window):
        outer = tk.Frame(parent_window, bg=LIGHT)
        outer.pack(fill="both", expand=True)

        canvas = tk.Canvas(outer, bg=LIGHT, highlightthickness=0)
        scrollbar = tk.Scrollbar(outer, orient="vertical", command=canvas.yview)
        page = tk.Frame(canvas, bg=LIGHT)

        page_window = canvas.create_window((0, 0), window=page, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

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

        canvas.bind("<MouseWheel>", scroll)
        canvas.bind("<Button-4>", scroll)
        canvas.bind("<Button-5>", scroll)

        return page

    def open_course_detail_window(course_name):
        if course_name not in COURSE_DETAILS:
            return

        data = COURSE_DETAILS[course_name]

        detail_window = tk.Toplevel(parent)
        detail_window.title(course_name)
        detail_window.state("zoomed")
        detail_window.configure(bg=LIGHT)

        top = tk.Frame(detail_window, bg=PRIMARY, height=95)
        top.pack(fill="x")
        top.pack_propagate(False)

        tk.Label(
            top,
            text=course_name,
            bg=PRIMARY,
            fg=WHITE,
            font=("Arial", 28, "bold")
        ).pack(side="left", padx=35)

        tk.Button(
            top,
            text="Close",
            bg=YELLOW,
            fg="black",
            font=("Arial", 11, "bold"),
            bd=0,
            padx=22,
            pady=8,
            cursor="hand2",
            command=detail_window.destroy
        ).pack(side="right", padx=35)

        page = create_window_scroll(detail_window)

        overview = tk.Frame(page, bg=WHITE)
        overview.pack(fill="x", padx=45, pady=35)

        tk.Label(
            overview,
            text="Course Overview",
            bg=WHITE,
            fg=YELLOW,
            font=("Arial", 15, "bold")
        ).pack(anchor="w", padx=35, pady=(30, 5))

        tk.Label(
            overview,
            text=data.get("intro", ""),
            bg=WHITE,
            fg=TEXT,
            font=("Arial", 13),
            wraplength=1050,
            justify="left"
        ).pack(anchor="w", padx=35, pady=(10, 15))

        tk.Label(
            overview,
            text=f"Duration: {data.get('duration', 'Not specified')}",
            bg=WHITE,
            fg=PRIMARY,
            font=("Arial", 13, "bold")
        ).pack(anchor="w", padx=35, pady=(0, 25))

        action_row = tk.Frame(overview, bg=WHITE)
        action_row.pack(anchor="w", padx=35, pady=(0, 30))

        tk.Button(
            action_row,
            text="Enquire Now",
            bg=YELLOW,
            fg="black",
            font=("Arial", 11, "bold"),
            bd=0,
            padx=24,
            pady=10,
            cursor="hand2",
            command=lambda: (detail_window.destroy(), show_contact(content_frame, clear_page))
        ).pack(side="left", padx=(0, 10))

        tk.Button(
            action_row,
            text="Find Centre",
            bg=PRIMARY,
            fg=WHITE,
            font=("Arial", 11, "bold"),
            bd=0,
            padx=24,
            pady=10,
            cursor="hand2",
            command=lambda: (detail_window.destroy(), show_centres(content_frame, clear_page))
        ).pack(side="left", padx=10)

        tk.Button(
            action_row,
            text="Open in Main Page",
            bg=PRIMARY,
            fg=WHITE,
            font=("Arial", 11, "bold"),
            bd=0,
            padx=24,
            pady=10,
            cursor="hand2",
            command=lambda c=course_name: (
                detail_window.destroy(),
                __import__("courses").show_course_detail(content_frame, clear_page, c)
            )
        ).pack(side="left", padx=10)

        info = tk.Frame(page, bg=LIGHT)
        info.pack(fill="x", padx=45, pady=10)

        skills_box = tk.Frame(info, bg=WHITE)
        skills_box.pack(side="left", expand=True, fill="both", padx=12, pady=12)

        careers_box = tk.Frame(info, bg=WHITE)
        careers_box.pack(side="left", expand=True, fill="both", padx=12, pady=12)

        tk.Label(
            skills_box,
            text="What You Will Learn",
            bg=WHITE,
            fg=PRIMARY,
            font=("Arial", 22, "bold")
        ).pack(anchor="w", padx=30, pady=(28, 14))

        for skill in data.get("skills", []):
            tk.Label(
                skills_box,
                text=f"✓  {skill}",
                bg=WHITE,
                fg=TEXT,
                font=("Arial", 12)
            ).pack(anchor="w", padx=35, pady=5)

        tk.Label(
            careers_box,
            text="Career Opportunities",
            bg=WHITE,
            fg=PRIMARY,
            font=("Arial", 22, "bold")
        ).pack(anchor="w", padx=30, pady=(28, 14))

        for career in data.get("careers", []):
            tk.Label(
                careers_box,
                text=f"•  {career}",
                bg=WHITE,
                fg=TEXT,
                font=("Arial", 12)
            ).pack(anchor="w", padx=35, pady=5)

        centre_note = tk.Frame(page, bg=YELLOW)
        centre_note.pack(fill="x", padx=45, pady=35)

        tk.Label(
            centre_note,
            text=f"Interested in {course_name}?",
            bg=YELLOW,
            fg=PRIMARY,
            font=("Arial", 24, "bold")
        ).pack(side="left", padx=35, pady=28)

        tk.Button(
            centre_note,
            text="Find Nearby Centre",
            bg=PRIMARY,
            fg=WHITE,
            font=("Arial", 11, "bold"),
            bd=0,
            padx=25,
            pady=10,
            cursor="hand2",
            command=lambda: (detail_window.destroy(), show_centres(content_frame, clear_page))
        ).pack(side="right", padx=35)

    def open_search_results(course_results, query):
        result_window = tk.Toplevel(parent)
        result_window.title("Course Search Results")
        result_window.state("zoomed")
        result_window.configure(bg=LIGHT)

        top = tk.Frame(result_window, bg=PRIMARY, height=95)
        top.pack(fill="x")
        top.pack_propagate(False)

        tk.Label(
            top,
            text=f"Course Search Results ({len(course_results)})",
            bg=PRIMARY,
            fg=WHITE,
            font=("Arial", 26, "bold")
        ).pack(side="left", padx=35)

        tk.Button(
            top,
            text="Close",
            bg=YELLOW,
            fg="black",
            font=("Arial", 11, "bold"),
            bd=0,
            padx=22,
            pady=8,
            cursor="hand2",
            command=result_window.destroy
        ).pack(side="right", padx=35)

        page = create_window_scroll(result_window)

        tk.Label(
            page,
            text=f"Showing courses matching: {query}",
            bg=LIGHT,
            fg=PRIMARY,
            font=("Arial", 16, "bold")
        ).pack(anchor="w", padx=45, pady=(25, 10))

        if not course_results:
            tk.Label(
                page,
                text="No matching courses found. Try searching Python, Software, Robotics, CAD, Multimedia, Marketing, Finance, Hardware, or Certification.",
                bg=LIGHT,
                fg=DARK,
                font=("Arial", 14),
                wraplength=900,
                justify="left"
            ).pack(anchor="w", padx=45, pady=35)
            return

        for course_name, data in course_results:
            card = tk.Frame(page, bg=WHITE)
            card.pack(fill="x", padx=45, pady=10)

            tk.Label(
                card,
                text=course_name,
                bg=WHITE,
                fg=PRIMARY,
                font=("Arial", 20, "bold")
            ).pack(anchor="w", padx=25, pady=(20, 5))

            tk.Label(
                card,
                text=data.get("intro", ""),
                bg=WHITE,
                fg=TEXT,
                font=("Arial", 11),
                wraplength=1050,
                justify="left"
            ).pack(anchor="w", padx=25, pady=4)

            tk.Label(
                card,
                text=f"Duration: {data.get('duration', 'Not specified')}",
                bg=WHITE,
                fg=DARK,
                font=("Arial", 10, "bold")
            ).pack(anchor="w", padx=25, pady=4)

            skill_preview = ", ".join(data.get("skills", [])[:4])
            if skill_preview:
                tk.Label(
                    card,
                    text=f"Skills: {skill_preview}",
                    bg=WHITE,
                    fg=DARK,
                    font=("Arial", 10),
                    wraplength=1050,
                    justify="left"
                ).pack(anchor="w", padx=25, pady=4)

            button_row = tk.Frame(card, bg=WHITE)
            button_row.pack(anchor="w", padx=25, pady=(12, 20))

            tk.Button(
                button_row,
                text="View Details",
                bg=PRIMARY,
                fg=WHITE,
                font=("Arial", 10, "bold"),
                bd=0,
                padx=20,
                pady=8,
                cursor="hand2",
                command=lambda c=course_name: open_course_detail_window(c)
            ).pack(side="left", padx=(0, 10))

            tk.Button(
                button_row,
                text="Enquire",
                bg=YELLOW,
                fg="black",
                font=("Arial", 10, "bold"),
                bd=0,
                padx=20,
                pady=8,
                cursor="hand2",
                command=lambda: (result_window.destroy(), show_contact(content_frame, clear_page))
            ).pack(side="left")

    def open_search():
        popup = tk.Toplevel(parent)
        popup.title("Search Courses")
        popup.geometry("560x210")
        popup.configure(bg=WHITE)
        popup.resizable(False, False)

        tk.Label(
            popup,
            text="Search Courses",
            bg=WHITE,
            fg=PRIMARY,
            font=("Arial", 22, "bold")
        ).pack(pady=(25, 15))

        entry = tk.Entry(
            popup,
            width=40,
            font=("Arial", 14),
            relief="solid",
            bd=1
        )
        entry.pack(ipady=8)

        def perform_search(event=None):
            original_query = entry.get().strip()
            query = original_query.lower()

            if not query:
                return

            results = []
            seen = set()

            course_keywords = {
                "Software": "SOFTWARE",
                "Python": "SOFTWARE",
                "Web Development": "SOFTWARE",
                "Programming": "SOFTWARE",
                "App Development": "SOFTWARE",
                "Robotics": "ROBOTICS",
                "AI": "ROBOTICS",
                "Automation": "ROBOTICS",
                "Electronics": "ROBOTICS",
                "Multimedia": "MULTIMEDIA",
                "Graphic Design": "MULTIMEDIA",
                "Animation": "MULTIMEDIA",
                "VFX": "MULTIMEDIA",
                "Digital Marketing": "DIGITAL MARKETING",
                "SEO": "DIGITAL MARKETING",
                "Networking": "HARDWARE & NETWORKING",
                "Hardware": "HARDWARE & NETWORKING",
                "CAD": "CAD",
                "Accounting": "FINANCE & BUSINESS MANAGEMENT",
                "Finance": "FINANCE & BUSINESS MANAGEMENT",
                "Tally": "FINANCE & BUSINESS MANAGEMENT",
                "International Certifications": "INTERNATIONAL CERTIFICATIONS",
                "Certification": "INTERNATIONAL CERTIFICATIONS",
            }

            for keyword, course_name in course_keywords.items():
                if course_name not in COURSE_DETAILS:
                    continue

                course_data = COURSE_DETAILS[course_name]
                searchable = (
                    keyword + " " +
                    course_name + " " +
                    course_data.get("intro", "") + " " +
                    " ".join(course_data.get("skills", [])) + " " +
                    " ".join(course_data.get("careers", []))
                ).lower()

                if query in searchable or any(word in searchable for word in query.split()):
                    if course_name not in seen:
                        results.append((course_name, course_data))
                        seen.add(course_name)

            for course_name, course_data in COURSE_DETAILS.items():
                searchable = (
                    course_name + " " +
                    course_data.get("intro", "") + " " +
                    " ".join(course_data.get("skills", [])) + " " +
                    " ".join(course_data.get("careers", []))
                ).lower()

                if query in searchable or any(word in searchable for word in query.split()):
                    if course_name not in seen:
                        results.append((course_name, course_data))
                        seen.add(course_name)

            popup.destroy()
            open_search_results(results, original_query)

        tk.Button(
            popup,
            text="Search",
            bg=YELLOW,
            fg="black",
            font=("Arial", 11, "bold"),
            bd=0,
            padx=25,
            pady=8,
            cursor="hand2",
            command=perform_search
        ).pack(pady=15)

        entry.bind("<Return>", perform_search)
        entry.focus_set()

    def nav_item(text, command):
        label = tk.Label(
            navbar,
            text=text,
            bg=WHITE,
            fg=DARK,
            font=("Arial", 10, "bold"),
            padx=8,
            pady=28,
            cursor="hand2"
        )
        label.pack(side="left")

        label.bind("<Button-1>", lambda e: command())
        label.bind("<Enter>", lambda e: label.config(fg=YELLOW))
        label.bind("<Leave>", lambda e: label.config(fg=DARK))

    nav_item("Home", lambda: show_home(content_frame, clear_page))
    nav_item("About", lambda: show_about(content_frame, clear_page))
    nav_item("Courses", lambda: show_courses(content_frame, clear_page))
    nav_item("Centres", lambda: show_centres(content_frame, clear_page))
    nav_item("Contact Us", lambda: show_contact(content_frame, clear_page))

    right = tk.Frame(navbar, bg=WHITE)
    right.pack(side="right", padx=18)

    tk.Button(
        right,
        text="Search",
        bg=WHITE,
        fg=PRIMARY,
        font=("Arial", 10, "bold"),
        bd=1,
        padx=12,
        pady=6,
        cursor="hand2",
        command=open_search
    ).pack(side="left", padx=6)

    tk.Button(
        right,
        text="Enquiry",
        bg=YELLOW,
        fg="black",
        font=("Arial", 10, "bold"),
        bd=0,
        padx=14,
        pady=7,
        cursor="hand2",
        command=open_enquiry
    ).pack(side="left", padx=6)
