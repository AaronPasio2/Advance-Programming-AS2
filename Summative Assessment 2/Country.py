import tkinter as tk
from tkinter import messagebox
import requests
from PIL import Image, ImageTk
from io import BytesIO

# ============= CONFIGURATION =============
class Config:
    BG_MAIN = "#EBE1D1"       
    BG_CARD = "#41644A"       
    PRIMARY = "#0D4715"       
    SECONDARY = "#E9762B"     
    TEXT_MAIN = "#0D4715"     
    TEXT_LIGHT = "#EBE1D1"    
    TEXT_MUTED = "#6B8570"    
    ACCENT = "#E9762B"        
    INPUT_BG = "#FFFFFF"      
    BUTTON_BG = "#41644A"     
    CARD_LIGHT = "#F5EFE6"    
    BORDER = "#D4C5B0"        
    API_URL = "https://restcountries.com/v3.1"

# ============= API HANDLER =============
class APIHandler:
    
    @staticmethod
    def fetch_country_by_name(name):
        try:
            url = f"{Config.API_URL}/name/{name}"
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                return response.json()[0]
        except Exception:
            pass
        return None
    
    @staticmethod
    def fetch_image(url):
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                return Image.open(BytesIO(response.content))
        except Exception:
            pass
        return None

# ============= DATA PROCESSOR =============
class CountryData:
    
    def __init__(self, data):
        self.data = data
    
    def get_name(self):
        return self.data.get("name", {}).get("common", "N/A")
    
    def get_capital(self):
        caps = self.data.get("capital", [])
        return caps[0] if caps else "N/A"
    
    def get_region(self):
        return self.data.get("region", "N/A")
    
    def get_subregion(self):
        return self.data.get("subregion", "N/A")
    
    def get_population(self):
        return f"{self.data.get('population', 0):,}"
    
    def get_languages(self):
        langs = self.data.get("languages", {})
        return ", ".join(langs.values()) if langs else "N/A"
    
    def get_currencies(self):
        curr = self.data.get("currencies", {})
        if curr:
            return ", ".join(
                f"{v.get('name')} ({v.get('symbol', '')})" 
                for v in curr.values()
            )
        return "N/A"
    
    def get_flag_url(self):
        return self.data.get("flags", {}).get("png")
    
    def get_all_info(self):
        return [
            ("Capital", self.get_capital()),
            ("Region", self.get_region()),
            ("Subregion", self.get_subregion()),
            ("Population", self.get_population()),
            ("Languages", self.get_languages()),
            ("Currencies", self.get_currencies()),
        ]

# ============= UI COMPONENTS =============
class UIComponents:
    
    @staticmethod
    def create_header(parent):
        # Background Shadow
        shadow = tk.Frame(parent, bg="#D4C5B0", height=104)
        shadow.place(x=0, y=4, relwidth=1)
        
        header = tk.Frame(parent, bg=Config.BG_CARD, height=100)
        header.pack(fill="x")
        header.pack_propagate(False)
        
        # Top Line
        stripe = tk.Frame(header, bg=Config.ACCENT, height=4)
        stripe.pack(fill="x")
        
        title_frame = tk.Frame(header, bg=Config.BG_CARD)
        title_frame.place(relx=0.5, rely=0.5, anchor="center")
        
        tk.Label(title_frame, text="🌐", 
                 font=("Georgia", 42),
                 bg=Config.BG_CARD).pack(side="left", padx=12)
        
        tk.Label(title_frame, text="World Search",
                 font=("Georgia", 30, "bold"),
                 bg=Config.BG_CARD, fg=Config.TEXT_LIGHT).pack(side="left")
        
        return header
    
    @staticmethod
    def create_search_section(parent, search_callback, quick_callback):
        search_container = tk.Frame(parent, bg=Config.BG_MAIN)
        search_container.pack(pady=35)
        
        # Search Box
        shadow_frame = tk.Frame(search_container, bg=Config.BORDER)
        shadow_frame.pack()
        
        search_frame = tk.Frame(shadow_frame, bg=Config.CARD_LIGHT)
        search_frame.pack(padx=3, pady=3)
        
        # Inner Space
        inner_frame = tk.Frame(search_frame, bg=Config.CARD_LIGHT)
        inner_frame.pack(padx=5, pady=5)
        
        search_var = tk.StringVar()
        
        # Text Box Border
        entry_border = tk.Frame(inner_frame, bg=Config.BORDER)
        entry_border.pack(side="left", padx=(10, 5))
        
        entry = tk.Entry(entry_border, textvariable=search_var,
                        font=("Segoe UI", 15), width=35,
                        bg=Config.INPUT_BG, fg=Config.TEXT_MAIN,
                        insertbackground=Config.PRIMARY, relief="flat", bd=0)
        entry.pack(ipady=16, padx=2, pady=2)
        entry.bind("<Return>", lambda e: search_callback())
        
        # Interactive Button
        btn_frame = tk.Frame(inner_frame, bg=Config.BORDER)
        btn_frame.pack(side="left", padx=(5, 10))
        
        btn = tk.Button(btn_frame, text="🔍 Search",
                       command=search_callback,
                       bg=Config.ACCENT, fg=Config.TEXT_LIGHT,
                       font=("Segoe UI", 13, "bold"),
                       relief="flat", cursor="hand2",
                       padx=35, pady=16, bd=0,
                       activebackground=Config.PRIMARY,
                       activeforeground=Config.TEXT_LIGHT)
        btn.pack(padx=2, pady=2)
        
        # Quick Search Buttons
        quick = tk.Frame(parent, bg=Config.BG_MAIN)
        quick.pack(pady=15)
        
        tk.Label(quick, text="Quick Search:", 
                font=("Segoe UI", 10), 
                bg=Config.BG_MAIN, 
                fg=Config.TEXT_MUTED).pack(pady=(0, 8))
        
        btn_container = tk.Frame(quick, bg=Config.BG_MAIN)
        btn_container.pack()
        
        countries = ["🇺🇸 USA", "🇯🇵 Japan", "🇩🇪 Germany", "🇫🇷 France", "🇦🇺 Australia"]
        country_names = ["USA", "Japan", "Germany", "France", "Australia"]
        
        for i, (display, name) in enumerate(zip(countries, country_names)):
            btn_border = tk.Frame(btn_container, bg=Config.BORDER)
            btn_border.pack(side="left", padx=4)
            
            quick_btn = tk.Button(btn_border, text=display,
                         command=lambda c=name: quick_callback(c),
                         bg=Config.BUTTON_BG, fg=Config.TEXT_LIGHT,
                         font=("Segoe UI", 11, "bold"),
                         relief="flat", cursor="hand2",
                         padx=20, pady=10, bd=0,
                         activebackground=Config.ACCENT,
                         activeforeground=Config.TEXT_LIGHT)
            quick_btn.pack(padx=2, pady=2)
        
        return search_var
    
    @staticmethod
    def create_info_card(parent, title, content_builder):
        """Creates an enhanced info card with better depth"""
        # Background Shadow
        shadow = tk.Frame(parent, bg=Config.BORDER)
        shadow.pack(fill="both", expand=True)
        
        card = tk.Frame(shadow, bg=Config.BG_CARD)
        card.pack(fill="both", expand=True, padx=3, pady=3)
        
        # Title Bar
        title_bar = tk.Frame(card, bg=Config.PRIMARY)
        title_bar.pack(fill="x")
        
        tk.Label(title_bar, text=f"✦ {title}",
                font=("Georgia", 13, "bold"),
                bg=Config.PRIMARY, fg=Config.TEXT_LIGHT).pack(pady=12)
        
        content_builder(card)
        
        return shadow
    
    @staticmethod
    def create_info_row(parent, label, value):
        """Creates enhanced info rows with better spacing"""
        row_container = tk.Frame(parent, bg=Config.BG_CARD)
        row_container.pack(fill="x", pady=4, padx=15)
        
        row = tk.Frame(row_container, bg=Config.CARD_LIGHT)
        row.pack(fill="x")
        
        # Highlighted Label
        label_frame = tk.Frame(row, bg=Config.ACCENT, width=140)
        label_frame.pack(side="left", fill="y")
        label_frame.pack_propagate(False)
        
        tk.Label(label_frame, text=label.upper(),
                font=("Segoe UI", 9, "bold"),
                bg=Config.ACCENT, fg=Config.TEXT_LIGHT,
                anchor="center").pack(expand=True, pady=12)
        
        # Information Area
        tk.Label(row, text=value,
                font=("Segoe UI", 11),
                bg=Config.CARD_LIGHT, fg=Config.TEXT_MAIN,
                anchor="w", wraplength=350,
                justify="left").pack(side="left", padx=20, pady=12, 
                                    fill="x", expand=True)

# ============= MAIN APPLICATION =============
class CountryApp:
    """Main application class"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Country Explorer")
        self.root.geometry("1150x950")
        self.root.configure(bg=Config.BG_MAIN)
       
        
        self.api = APIHandler()
        self.ui = UIComponents()
        self.search_var = None
        self.main_frame = None
        self.canvas = None
        self.scrollbar = None
        self.scrollable_frame = None
        
        self.setup_ui()
    
    def setup_ui(self):
        """Initialize UI components"""
        self.ui.create_header(self.root)
        self.search_var = self.ui.create_search_section(
            self.root, 
            self.search_country, 
            self.quick_search
        )
        
        # Scroll Area
        container = tk.Frame(self.root, bg=Config.BG_MAIN)
        container.pack(fill="both", expand=True, padx=50, pady=20)
        
        # Canvas and Scroll Bar
        self.canvas = tk.Canvas(container, bg=Config.BG_MAIN, highlightthickness=0)
        self.scrollbar = tk.Scrollbar(container, orient="vertical", command=self.canvas.yview)
        
        # Content Frame
        self.scrollable_frame = tk.Frame(self.canvas, bg=Config.BG_MAIN)
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self._on_frame_configure()
        )
        
        self.canvas_window = self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="n")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        
        # Center Content
        self.canvas.bind("<Configure>", self._on_canvas_configure)
        
        # Show Canvas
        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")
        
        # Mouse Scroll
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)
        self.canvas.bind_all("<Button-4>", self._on_mousewheel)  # Linux
        self.canvas.bind_all("<Button-5>", self._on_mousewheel)  # Linux
        
        # Main Content Frame
        self.main_frame = self.scrollable_frame
        
        self.show_welcome()
    
    def _on_frame_configure(self):
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))
    
    def _on_canvas_configure(self, event):
        canvas_width = event.width
        frame_width = self.scrollable_frame.winfo_reqwidth()
        
        if frame_width < canvas_width:
            # Center Frame
            x_position = (canvas_width - frame_width) // 2
        else:
            x_position = 0
        
        self.canvas.coords(self.canvas_window, x_position, 0)
    
    def _on_mousewheel(self, event):
        if event.num == 5 or event.delta < 0:
            self.canvas.yview_scroll(1, "units")
        elif event.num == 4 or event.delta > 0:
            self.canvas.yview_scroll(-1, "units")
    
    def show_welcome(self):
        self.clear_display()
        
        # Welcome Box
        shadow = tk.Frame(self.main_frame, bg=Config.BORDER)
        shadow.pack(pady=50)
        
        card = tk.Frame(shadow, bg=Config.CARD_LIGHT, width=650, height=420)
        card.pack(padx=4, pady=4)
        card.pack_propagate(False)
        
        # Top Bar
        top_bar = tk.Frame(card, bg=Config.ACCENT, height=6)
        top_bar.pack(fill="x")
        
        content = tk.Frame(card, bg=Config.CARD_LIGHT)
        content.pack(expand=True)
        
        tk.Label(content, text="🗺️", font=("Georgia", 90),
                bg=Config.CARD_LIGHT).pack(pady=(30, 15))
        
        tk.Label(content, text="Discover Countries Worldwide",
                font=("Georgia", 26, "bold"),
                bg=Config.CARD_LIGHT, fg=Config.PRIMARY).pack(pady=8)
        
        tk.Label(content, text="Explore detailed information about any country",
                font=("Segoe UI", 14),
                bg=Config.CARD_LIGHT, fg=Config.TEXT_MUTED).pack(pady=5)
        
        tk.Label(content, text="━━━━━━━━━━━",
                font=("Segoe UI", 12),
                bg=Config.CARD_LIGHT, fg=Config.ACCENT).pack(pady=10)
        
        tk.Label(content, text="Start by searching above or use quick search",
                font=("Segoe UI", 11, "italic"),
                bg=Config.CARD_LIGHT, fg=Config.TEXT_MUTED).pack(pady=(5, 30))
        
        # Go to Top
        self.canvas.yview_moveto(0)
    
    def quick_search(self, country):
        self.search_var.set(country)
        self.search_country()
    
    def search_country(self):
        name = self.search_var.get().strip()
        if not name:
            messagebox.showwarning("Input Required", "Please enter a country name")
            return
        
        self.show_loading()
        self.root.after(100, lambda: self.fetch_and_display(name))
    
    def fetch_and_display(self, name):
        raw_data = self.api.fetch_country_by_name(name)
        
        if raw_data:
            country_data = CountryData(raw_data)
            self.display_country(country_data)
        else:
            self.show_welcome()
            messagebox.showerror("Not Found", f"'{name}' not found.")
    
    def show_loading(self):
        self.clear_display()
        
        loading_frame = tk.Frame(self.main_frame, bg=Config.CARD_LIGHT, width=400, height=200)
        loading_frame.pack(pady=100)
        loading_frame.pack_propagate(False)
        
        tk.Label(loading_frame, text="🌍",
                font=("Georgia", 60),
                bg=Config.CARD_LIGHT).pack(pady=20)
        
        tk.Label(loading_frame, text="Loading...",
                font=("Georgia", 22, "bold"),
                bg=Config.CARD_LIGHT, fg=Config.PRIMARY).pack()
        self.canvas.yview_moveto(0)
    
    def display_country(self, country_data):
        self.clear_display()
        
        # Country Name Header
        shadow = tk.Frame(self.main_frame, bg=Config.BORDER)
        shadow.pack(fill="x", pady=(0, 25))
        
        name_card = tk.Frame(shadow, bg=Config.BG_CARD)
        name_card.pack(fill="x", padx=3, pady=3)
        
        # Top Line
        tk.Frame(name_card, bg=Config.ACCENT, height=5).pack(fill="x")
        
        tk.Label(name_card, text=country_data.get_name(),
                font=("Georgia", 36, "bold"),
                bg=Config.BG_CARD, fg=Config.TEXT_LIGHT).pack(pady=25)
        
        # Information Layout
        content = tk.Frame(self.main_frame, bg=Config.BG_MAIN)
        content.pack(fill="both", expand=True)
        
        # Flag Box
        flag_card = self.ui.create_info_card(
            content, "FLAG",
            lambda parent: self.display_flag(parent, country_data.get_flag_url())
        )
        flag_card.pack(side="left", fill="both", expand=True, padx=(0, 15))
        
        # Info Box
        info_card = self.ui.create_info_card(
            content, "INFORMATION",
            lambda parent: self.display_info(parent, country_data)
        )
        info_card.pack(side="right", fill="both", expand=True, padx=(15, 0))
        
        # Go to Top
        self.canvas.yview_moveto(0)
    
    def display_flag(self, parent, url):
        flag_container = tk.Frame(parent, bg=Config.BG_CARD)
        flag_container.pack(padx=20, pady=20, fill="both", expand=True)
        
        img = self.api.fetch_image(url)
        if img:
            img = img.resize((480, 320), Image.LANCZOS)
            photo = ImageTk.PhotoImage(img)
            
            # Flag Border
            border = tk.Frame(flag_container, bg=Config.BORDER)
            border.pack(expand=True)
            
            lbl = tk.Label(border, image=photo, bg=Config.BG_CARD)
            lbl.pack(padx=3, pady=3)
            lbl.image = photo
        else:
            tk.Label(flag_container, text="🏳️",
                    font=("Georgia", 60),
                    bg=Config.BG_CARD, fg=Config.TEXT_LIGHT).pack(pady=30)
            tk.Label(flag_container, text="Flag unavailable",
                    bg=Config.BG_CARD, fg=Config.TEXT_LIGHT,
                    font=("Segoe UI", 12)).pack()
    
    def display_info(self, parent, country_data):
        info_container = tk.Frame(parent, bg=Config.BG_CARD)
        info_container.pack(fill="both", expand=True)
        
        # Empty Space
        tk.Frame(info_container, bg=Config.BG_CARD, height=10).pack()
        
        for label, value in country_data.get_all_info():
            self.ui.create_info_row(info_container, label, value)
        
        # Bottom Margin
        tk.Frame(info_container, bg=Config.BG_CARD, height=15).pack()
    
    def clear_display(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()

# ============= RUN APPLICATION =============
if __name__ == "__main__":
    root = tk.Tk()
    app = CountryApp(root)
    root.mainloop()