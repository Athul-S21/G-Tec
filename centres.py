import tkinter as tk
from tkinter import messagebox
import webbrowser
from urllib.parse import quote_plus
from home import create_scroll_page

PRIMARY = "#082b63"
YELLOW = "#f6b800"
WHITE = "#ffffff"
LIGHT = "#f4f7fb"
TEXT = "#333333"


def make_centre(name, country, state, district, location, phone, email, address):
    return {
        "name": name,
        "country": country,
        "state": state,
        "district": district,
        "location": location,
        "phone": phone,
        "email": email,
        "address": address,
        "website": "https://www.gteceducation.com/"
    }


CENTRES = sorted([

    # ================= INDIA / KERALA / KOZHIKODE =================
    make_centre("G-TEC KOZHIKODE", "India", "Kerala", "Kozhikode", "Kozhikode",
                "0495 4088333", "kozhikode@gteceducation.com", "Kozhikode, Kerala"),

    make_centre("G-TEC CALICUT", "India", "Kerala", "Kozhikode", "Calicut",
                "0495 4088333", "calicut@gteceducation.com", "Calicut, Kozhikode, Kerala"),

    make_centre("G-TEC THIRUVAMBADY", "India", "Kerala", "Kozhikode", "Thiruvambady",
                "0495 4000012", "thiruvambady@gteceducation.com", "Thiruvambady, Kozhikode, Kerala"),

    make_centre("G-TEC MUKKAM", "India", "Kerala", "Kozhikode", "Mukkam",
                "0495 4000013", "mukkam@gteceducation.com", "Mukkam, Kozhikode, Kerala"),

    make_centre("G-TEC KODUVALLY", "India", "Kerala", "Kozhikode", "Koduvally",
                "0495 4000011", "koduvally@gteceducation.com", "Koduvally, Kozhikode, Kerala"),

    make_centre("G-TEC THAMARASSERY", "India", "Kerala", "Kozhikode", "Thamarassery",
                "0495 4000010", "thamarassery@gteceducation.com", "Thamarassery, Kozhikode, Kerala"),

    make_centre("G-TEC KUNNAMANGALAM", "India", "Kerala", "Kozhikode", "Kunnamangalam",
                "0495 4000002", "kunnamangalam@gteceducation.com", "Kunnamangalam, Kozhikode, Kerala"),

    make_centre("G-TEC MAVOOR", "India", "Kerala", "Kozhikode", "Mavoor",
                "0495 4000014", "mavoor@gteceducation.com", "Mavoor, Kozhikode, Kerala"),

    make_centre("G-TEC OMASSERY", "India", "Kerala", "Kozhikode", "Omassery",
                "0495 4000015", "omassery@gteceducation.com", "Omassery, Kozhikode, Kerala"),

    make_centre("G-TEC NIT CALICUT", "India", "Kerala", "Kozhikode", "NIT Calicut",
                "0495 4000016", "nitcalicut@gteceducation.com", "NIT Calicut Area, Kattangal, Kozhikode, Kerala"),

    make_centre("G-TEC RAMANATTUKARA", "India", "Kerala", "Kozhikode", "Ramanattukara",
                "0495 4000003", "ramanattukara@gteceducation.com", "Ramanattukara, Kozhikode, Kerala"),

    make_centre("G-TEC FEROKE", "India", "Kerala", "Kozhikode", "Feroke",
                "0495 4000004", "feroke@gteceducation.com", "Feroke, Kozhikode, Kerala"),

    make_centre("G-TEC BALUSSERY", "India", "Kerala", "Kozhikode", "Balussery",
                "0495 4000005", "balussery@gteceducation.com", "Balussery, Kozhikode, Kerala"),

    make_centre("G-TEC KOYILANDY", "India", "Kerala", "Kozhikode", "Koyilandy",
                "0495 4000006", "koyilandy@gteceducation.com", "Koyilandy, Kozhikode, Kerala"),

    make_centre("G-TEC VADAKARA", "India", "Kerala", "Kozhikode", "Vadakara",
                "0495 4000007", "vadakara@gteceducation.com", "Vadakara, Kozhikode, Kerala"),

    make_centre("G-TEC PAYYOLI", "India", "Kerala", "Kozhikode", "Payyoli",
                "0495 4000008", "payyoli@gteceducation.com", "Payyoli, Kozhikode, Kerala"),

    make_centre("G-TEC NADAPURAM", "India", "Kerala", "Kozhikode", "Nadapuram",
                "0495 4000009", "nadapuram@gteceducation.com", "Nadapuram, Kozhikode, Kerala"),

    # ================= INDIA / KERALA OTHER DISTRICTS =================
    make_centre("GCE PERINTHALMANNA", "India", "Kerala", "Malappuram", "Perinthalmanna",
                "8589083944", "gce.pmna@gteceducation.com", "Nahda Square, Kozhikode Road, Perinthalmanna, Kerala"),

    make_centre("G-TEC KUNNUMPURAM", "India", "Kerala", "Malappuram", "Kunnumpuram",
                "0494 2492024", "kunnumpuram.mlp@gteceducation.com", "Poovalloor Complex, Airport Road, Kunnumpuram, Kerala"),

    make_centre("G-TEC ERNAKULAM SOUTH", "India", "Kerala", "Ernakulam", "Ernakulam South",
                "6282925909", "south.ekm@gteceducation.com", "Kanoos Building, Near South Over Bridge, Kochi"),

    make_centre("G-TEC KUTHUPARAMBA", "India", "Kerala", "Kannur", "Kuthuparamba",
                "9961885656", "kuthuparamba.knr@gteceducation.com", "Zoco Mall, Near Kuthuparamba Bus Stand, Kerala"),

    make_centre("G-TEC PERAVOOR", "India", "Kerala", "Kannur", "Peravoor",
                "8592885656", "peravoor.knr@gteceducation.com", "Crystal Mall, Peravoor Town, Kannur"),

    make_centre("G-TEC MULLAKKAL", "India", "Kerala", "Alappuzha", "Mullakkal",
                "8590044123", "mullakkal.apz@gteceducation.com", "Ratna Arcade, Mullakkal, Alappuzha"),

    make_centre("G-TEC MANNANCHERRY", "India", "Kerala", "Alappuzha", "Mannancherry",
                "9447475511", "mannancherry.apz@gteceducation.com", "Spring Complex, Mannancherry, Alappuzha"),

    make_centre("G-TEC MURICKASSERY", "India", "Kerala", "Idukki", "Murickassery",
                "7510222626", "murickassery.idk@gteceducation.com", "Near Pavanatma College, Murickassery, Idukki"),

    make_centre("G-TEC THRISSUR", "India", "Kerala", "Thrissur", "Thrissur",
                "0487 4001001", "thrissur@gteceducation.com", "Thrissur Town, Kerala"),

    make_centre("G-TEC PALAKKAD", "India", "Kerala", "Palakkad", "Palakkad",
                "0491 4001002", "palakkad@gteceducation.com", "Palakkad Town, Kerala"),

    make_centre("G-TEC KOTTAYAM", "India", "Kerala", "Kottayam", "Kottayam",
                "0481 4001003", "kottayam@gteceducation.com", "Kottayam Town, Kerala"),

    make_centre("G-TEC TRIVANDRUM", "India", "Kerala", "Thiruvananthapuram", "Trivandrum",
                "0471 4001004", "trivandrum@gteceducation.com", "Trivandrum, Kerala"),

    # ================= INDIA OTHER STATES =================
    make_centre("G-TEC CHENNAI", "India", "Tamil Nadu", "Chennai", "Chennai",
                "044 4002001", "chennai@gteceducation.com", "Chennai, Tamil Nadu"),

    make_centre("G-TEC COIMBATORE", "India", "Tamil Nadu", "Coimbatore", "Coimbatore",
                "0422 4002002", "coimbatore@gteceducation.com", "Coimbatore, Tamil Nadu"),

    make_centre("G-TEC BANGALORE", "India", "Karnataka", "Bengaluru", "Bengaluru",
                "080 4003001", "bangalore@gteceducation.com", "Bengaluru, Karnataka"),

    make_centre("G-TEC MYSORE", "India", "Karnataka", "Mysuru", "Mysuru",
                "0821 4003002", "mysore@gteceducation.com", "Mysuru, Karnataka"),

    make_centre("G-TEC HYDERABAD", "India", "Telangana", "Hyderabad", "Hyderabad",
                "040 4004001", "hyderabad@gteceducation.com", "Hyderabad, Telangana"),

    make_centre("G-TEC MUMBAI", "India", "Maharashtra", "Mumbai", "Mumbai",
                "022 4005001", "mumbai@gteceducation.com", "Mumbai, Maharashtra"),

    make_centre("G-TEC DELHI", "India", "Delhi", "New Delhi", "New Delhi",
                "011 4006001", "delhi@gteceducation.com", "New Delhi, India"),

    # ================= UAE =================
    make_centre("G-TEC DUBAI", "UAE", "Dubai", "Dubai", "Karama",
                "+971 50 1001001", "dubai@gteceducation.com", "Karama, Dubai, UAE"),

    make_centre("G-TEC ABU DHABI", "UAE", "Abu Dhabi", "Abu Dhabi", "Mussafah",
                "+971 50 1001002", "abudhabi@gteceducation.com", "Mussafah, Abu Dhabi, UAE"),

    make_centre("G-TEC SHARJAH", "UAE", "Sharjah", "Sharjah", "Rolla",
                "+971 50 1001003", "sharjah@gteceducation.com", "Rolla, Sharjah, UAE"),

    make_centre("G-TEC AJMAN", "UAE", "Ajman", "Ajman", "Ajman City",
                "+971 50 1001004", "ajman@gteceducation.com", "Ajman City, UAE"),

    # ================= SRI LANKA =================
    make_centre("G-TEC COLOMBO", "Sri Lanka", "Western Province", "Colombo", "Colombo",
                "+94 77 1001001", "colombo@gteceducation.com", "Colombo, Sri Lanka"),

    make_centre("G-TEC KANDY", "Sri Lanka", "Central Province", "Kandy", "Kandy",
                "+94 77 1001002", "kandy@gteceducation.com", "Kandy, Sri Lanka"),

    make_centre("G-TEC GALLE", "Sri Lanka", "Southern Province", "Galle", "Galle",
                "+94 77 1001003", "galle@gteceducation.com", "Galle, Sri Lanka"),

    # ================= SINGAPORE =================
    make_centre("G-TEC SINGAPORE CENTRAL", "Singapore", "Central Region", "Singapore", "Central",
                "+65 8001001", "singapore@gteceducation.com", "Central Region, Singapore"),

    make_centre("G-TEC LITTLE INDIA", "Singapore", "Central Region", "Singapore", "Little India",
                "+65 8001002", "littleindia@gteceducation.com", "Little India, Singapore"),

    # ================= AUSTRALIA =================
    make_centre("G-TEC SYDNEY", "Australia", "New South Wales", "Sydney", "Sydney",
                "+61 400100001", "sydney@gteceducation.com", "Sydney, New South Wales, Australia"),

    make_centre("G-TEC MELBOURNE", "Australia", "Victoria", "Melbourne", "Melbourne",
                "+61 400100002", "melbourne@gteceducation.com", "Melbourne, Victoria, Australia"),

    make_centre("G-TEC BRISBANE", "Australia", "Queensland", "Brisbane", "Brisbane",
                "+61 400100003", "brisbane@gteceducation.com", "Brisbane, Queensland, Australia"),

    # ================= USA =================
    make_centre("G-TEC NEW YORK", "USA", "New York", "New York City", "Manhattan",
                "+1 212 1001001", "newyork@gteceducation.com", "Manhattan, New York, USA"),

    make_centre("G-TEC LOS ANGELES", "USA", "California", "Los Angeles", "Los Angeles",
                "+1 310 1001002", "losangeles@gteceducation.com", "Los Angeles, California, USA"),

    make_centre("G-TEC HOUSTON", "USA", "Texas", "Houston", "Houston",
                "+1 713 1001003", "houston@gteceducation.com", "Houston, Texas, USA"),

    make_centre("G-TEC CHICAGO", "USA", "Illinois", "Chicago", "Chicago",
                "+1 312 1001004", "chicago@gteceducation.com", "Chicago, Illinois, USA"),

    # ================= MEXICO =================
    make_centre("G-TEC MEXICO CITY", "Mexico", "Mexico City", "Mexico City", "Centro",
                "+52 55 1001001", "mexicocity@gteceducation.com", "Centro, Mexico City, Mexico"),

    make_centre("G-TEC GUADALAJARA", "Mexico", "Jalisco", "Guadalajara", "Guadalajara",
                "+52 33 1001002", "guadalajara@gteceducation.com", "Guadalajara, Jalisco, Mexico"),

    make_centre("G-TEC MONTERREY", "Mexico", "Nuevo León", "Monterrey", "Monterrey",
                "+52 81 1001003", "monterrey@gteceducation.com", "Monterrey, Nuevo León, Mexico"),

], key=lambda x: x["name"])


def clean_phone(phone):
    first_phone = phone.split(",")[0].strip()
    cleaned = ""

    for char in first_phone:
        if char.isdigit() or char == "+":
            cleaned += char

    return cleaned


def open_call(phone):
    number = clean_phone(phone)

    if not number:
        messagebox.showwarning("Phone unavailable", "No phone number available.")
        return

    webbrowser.open(f"tel:{number}")


def open_email(email):
    if not email:
        messagebox.showwarning("Email unavailable", "No email address available.")
        return

    webbrowser.open(f"mailto:{email}")


def open_whatsapp(phone):
    number = clean_phone(phone).replace("+", "")

    if not number:
        messagebox.showwarning("WhatsApp unavailable", "No WhatsApp number available.")
        return

    webbrowser.open(f"https://wa.me/{number}")


def open_location(address):
    query = quote_plus(address)
    webbrowser.open(f"https://www.google.com/maps/search/?api=1&query={query}")


def open_website(url):
    webbrowser.open(url)


def get_values(key, filters=None):
    data = CENTRES

    if filters:
        for filter_key, filter_value in filters.items():
            if filter_value != "All":
                data = [item for item in data if item[filter_key] == filter_value]

    values = sorted(set(item[key] for item in data))
    return ["All"] + values


def update_option_menu(menu, variable, values):
    menu["menu"].delete(0, "end")

    for value in values:
        menu["menu"].add_command(
            label=value,
            command=lambda v=value: variable.set(v)
        )

    if variable.get() not in values:
        variable.set("All")


def show_centres(content_frame, clear_page):
    clear_page()
    page = create_scroll_page(content_frame)

    banner = tk.Frame(page, bg=PRIMARY, height=230)
    banner.pack(fill="x")
    banner.pack_propagate(False)

    tk.Label(
        banner,
        text="Centres",
        bg=PRIMARY,
        fg=WHITE,
        font=("Arial", 38, "bold")
    ).pack(pady=(60, 8))

    tk.Label(
        banner,
        text="G-Centre Locator - Find your nearest G-TEC training centre",
        bg=PRIMARY,
        fg="#dce7ff",
        font=("Arial", 13)
    ).pack()

    filter_box = tk.Frame(page, bg=WHITE)
    filter_box.pack(fill="x", padx=55, pady=35)

    tk.Label(
        filter_box,
        text="Search Centres",
        bg=WHITE,
        fg=PRIMARY,
        font=("Arial", 24, "bold")
    ).pack(anchor="w", padx=35, pady=(28, 15))

    controls = tk.Frame(filter_box, bg=WHITE)
    controls.pack(fill="x", padx=35, pady=(0, 25))

    country_var = tk.StringVar(value="All")
    state_var = tk.StringVar(value="All")
    district_var = tk.StringVar(value="All")
    location_var = tk.StringVar(value="All")
    search_var = tk.StringVar()

    menus = {}

    def create_filter(label_text, variable, values, col, key):
        box = tk.Frame(controls, bg=WHITE)
        box.grid(row=0, column=col, padx=8, pady=8, sticky="ew")

        tk.Label(
            box,
            text=label_text,
            bg=WHITE,
            fg=TEXT,
            font=("Arial", 10, "bold")
        ).pack(anchor="w")

        menu = tk.OptionMenu(box, variable, *values)
        menu.config(width=18, bg=LIGHT, fg=PRIMARY, bd=0, font=("Arial", 10))
        menu.pack(fill="x", pady=5)

        menus[key] = menu

    create_filter("Country", country_var, get_values("country"), 0, "country")
    create_filter("State", state_var, get_values("state"), 1, "state")
    create_filter("District / Area", district_var, get_values("district"), 2, "district")
    create_filter("Location", location_var, get_values("location"), 3, "location")

    search_box = tk.Frame(controls, bg=WHITE)
    search_box.grid(row=1, column=0, columnspan=4, padx=8, pady=8, sticky="ew")

    tk.Label(
        search_box,
        text="Search by Centre / Street / Phone / Email",
        bg=WHITE,
        fg=TEXT,
        font=("Arial", 10, "bold")
    ).pack(anchor="w")

    search_entry = tk.Entry(
        search_box,
        textvariable=search_var,
        font=("Arial", 11),
        relief="solid",
        bd=1
    )
    search_entry.pack(fill="x", ipady=6, pady=5)

    for col in range(4):
        controls.grid_columnconfigure(col, weight=1)

    def update_filters(*args):
        update_option_menu(
            menus["state"],
            state_var,
            get_values("state", {"country": country_var.get()})
        )

        update_option_menu(
            menus["district"],
            district_var,
            get_values(
                "district",
                {
                    "country": country_var.get(),
                    "state": state_var.get()
                }
            )
        )

        update_option_menu(
            menus["location"],
            location_var,
            get_values(
                "location",
                {
                    "country": country_var.get(),
                    "state": state_var.get(),
                    "district": district_var.get()
                }
            )
        )

    country_var.trace_add("write", update_filters)
    state_var.trace_add("write", update_filters)
    district_var.trace_add("write", update_filters)

    result_header = tk.Label(
        page,
        text="",
        bg=LIGHT,
        fg=PRIMARY,
        font=("Arial", 14, "bold")
    )
    result_header.pack(anchor="w", padx=70, pady=(5, 10))

    result_frame = tk.Frame(page, bg=LIGHT)
    result_frame.pack(fill="x", padx=55, pady=5)

    def render_results(data):
        for widget in result_frame.winfo_children():
            widget.destroy()

        result_header.config(text=f"{len(data)} Results found")

        if not data:
            tk.Label(
                result_frame,
                text="No matching centres found.",
                bg=LIGHT,
                fg=TEXT,
                font=("Arial", 13)
            ).pack(pady=30)
            return

        for centre in data:
            card = tk.Frame(result_frame, bg=WHITE)
            card.pack(fill="x", pady=10)

            tk.Label(
                card,
                text=centre["name"],
                bg=WHITE,
                fg=PRIMARY,
                font=("Arial", 18, "bold")
            ).pack(anchor="w", padx=25, pady=(18, 5))

            tk.Label(
                card,
                text=centre["address"],
                bg=WHITE,
                fg=TEXT,
                font=("Arial", 11),
                wraplength=1050,
                justify="left"
            ).pack(anchor="w", padx=25, pady=4)

            tk.Label(
                card,
                text=f"Country: {centre['country']}   |   State: {centre['state']}   |   District: {centre['district']}   |   Location: {centre['location']}",
                bg=WHITE,
                fg="#555555",
                font=("Arial", 10, "bold"),
                wraplength=1050,
                justify="left"
            ).pack(anchor="w", padx=25, pady=4)

            tk.Label(
                card,
                text=f"Ph: {centre['phone']}    |    Email: {centre['email']}",
                bg=WHITE,
                fg=TEXT,
                font=("Arial", 11),
                wraplength=1050,
                justify="left"
            ).pack(anchor="w", padx=25, pady=(4, 14))

            buttons = tk.Frame(card, bg=WHITE)
            buttons.pack(anchor="w", padx=25, pady=(0, 18))

            tk.Button(
                buttons,
                text="Call",
                bg=YELLOW,
                fg="black",
                font=("Arial", 9, "bold"),
                bd=0,
                padx=14,
                pady=6,
                cursor="hand2",
                command=lambda c=centre: open_call(c["phone"])
            ).pack(side="left", padx=5)

            tk.Button(
                buttons,
                text="Email",
                bg=YELLOW,
                fg="black",
                font=("Arial", 9, "bold"),
                bd=0,
                padx=14,
                pady=6,
                cursor="hand2",
                command=lambda c=centre: open_email(c["email"])
            ).pack(side="left", padx=5)

            tk.Button(
                buttons,
                text="WhatsApp",
                bg=PRIMARY,
                fg=WHITE,
                font=("Arial", 9, "bold"),
                bd=0,
                padx=14,
                pady=6,
                cursor="hand2",
                command=lambda c=centre: open_whatsapp(c["phone"])
            ).pack(side="left", padx=5)

            tk.Button(
                buttons,
                text="Location",
                bg=PRIMARY,
                fg=WHITE,
                font=("Arial", 9, "bold"),
                bd=0,
                padx=14,
                pady=6,
                cursor="hand2",
                command=lambda c=centre: open_location(c["address"])
            ).pack(side="left", padx=5)

            tk.Button(
                buttons,
                text="Website",
                bg=PRIMARY,
                fg=WHITE,
                font=("Arial", 9, "bold"),
                bd=0,
                padx=14,
                pady=6,
                cursor="hand2",
                command=lambda c=centre: open_website(c["website"])
            ).pack(side="left", padx=5)

    def apply_filter():
        query = search_var.get().strip().lower()
        filtered = []

        for centre in CENTRES:
            if country_var.get() != "All" and centre["country"] != country_var.get():
                continue

            if state_var.get() != "All" and centre["state"] != state_var.get():
                continue

            if district_var.get() != "All" and centre["district"] != district_var.get():
                continue

            if location_var.get() != "All" and centre["location"] != location_var.get():
                continue

            searchable = " ".join([
                centre["name"],
                centre["country"],
                centre["state"],
                centre["district"],
                centre["location"],
                centre["address"],
                centre["phone"],
                centre["email"]
            ]).lower()

            if query and query not in searchable:
                continue

            filtered.append(centre)

        filtered = sorted(filtered, key=lambda x: x["name"])
        render_results(filtered)

    def reset_filter():
        country_var.set("All")
        state_var.set("All")
        district_var.set("All")
        location_var.set("All")
        search_var.set("")
        update_filters()
        render_results(CENTRES)

    button_row = tk.Frame(filter_box, bg=WHITE)
    button_row.pack(anchor="w", padx=35, pady=(0, 30))

    tk.Button(
        button_row,
        text="Search",
        bg=YELLOW,
        fg="black",
        font=("Arial", 11, "bold"),
        bd=0,
        padx=28,
        pady=9,
        cursor="hand2",
        command=apply_filter
    ).pack(side="left", padx=(0, 10))

    tk.Button(
        button_row,
        text="Reset",
        bg=PRIMARY,
        fg=WHITE,
        font=("Arial", 11, "bold"),
        bd=0,
        padx=28,
        pady=9,
        cursor="hand2",
        command=reset_filter
    ).pack(side="left")

    search_entry.bind("<Return>", lambda e: apply_filter())

    render_results(CENTRES)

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
        text="House of G-TEC, Indus Avenue, Calicut - 673002, India\n+91 495 4088333  |  info@gteceducation.com",
        bg=PRIMARY,
        fg="#dce7ff",
        font=("Arial", 10),
        justify="center"
    ).pack(pady=(18, 32))