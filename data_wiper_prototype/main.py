import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import os
import threading
from wiper import SecureWiper
from certificate import CertificateGenerator
from logger import wipe_logger

class ProfessionalDataWiperApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Secure Data Wiper Pro")
        self.root.geometry("520x420")
        self.root.resizable(True, True)  # Allow resizing

        # Professional color schemes
        self.light_theme = {
            'primary': '#2C3E50',      # Professional dark blue
            'secondary': '#3498DB',    # Professional blue
            'accent': '#E74C3C',       # Professional red for buttons
            'success': '#27AE60',      # Professional green
            'warning': '#F39C12',      # Professional orange
            'light': '#ECF0F1',        # Professional light gray
            'dark': '#34495E',         # Professional dark gray
            'text': '#2C3E50',         # Professional text color
            'bg': '#F8F9FA'           # Professional background
        }

        self.dark_theme = {
            'primary': '#34495E',      # Dark blue-gray
            'secondary': '#2980B9',    # Darker blue
            'accent': '#E74C3C',       # Keep red for buttons
            'success': '#27AE60',      # Keep green for success
            'warning': '#F39C12',      # Keep orange for warning
            'light': '#BDC3C7',        # Darker light gray
            'dark': '#2C3E50',         # Darker gray
            'text': '#ECF0F1',         # Light text for dark background
            'bg': '#1A252F'           # Dark background
        }

        # Start with light theme
        self.is_dark_mode = False
        self.colors = self.light_theme.copy()

        # Set window background
        self.root.configure(bg=self.colors['bg'])

        # Set window icon if available
        try:
            self.root.iconbitmap('app_icon.ico')
        except:
            pass

        self.wiper = SecureWiper()
        self.cert_gen = CertificateGenerator()

        # UI Elements
        self.create_professional_ui()

    def toggle_dark_mode(self):
        """Toggle between light and dark themes"""
        self.is_dark_mode = not self.is_dark_mode

        if self.is_dark_mode:
            self.colors = self.dark_theme.copy()
            self.dark_mode_btn.config(text="☀️ Light Mode")
        else:
            self.colors = self.light_theme.copy()
            self.dark_mode_btn.config(text="🌙 Dark Mode")

        # Rebuild the UI with new theme
        self.rebuild_ui_with_theme()

    def rebuild_ui_with_theme(self):
        """Rebuild the UI with the current theme colors"""
        # Update root background
        self.root.configure(bg=self.colors['bg'])

        # Update all frames and widgets with new colors
        self.update_widget_colors(self.root)

    def update_widget_colors(self, widget):
        """Recursively update widget colors for theme switching"""
        try:
            # Update frame backgrounds
            if isinstance(widget, tk.Frame):
                widget.configure(bg=self.colors['bg'])

            # Update label colors
            elif isinstance(widget, tk.Label):
                if 'header' in str(widget).lower() or widget.cget('bg') == '#2C3E50':
                    widget.configure(bg=self.colors['primary'], fg=self.colors['light'])
                else:
                    widget.configure(bg=self.colors['bg'], fg=self.colors['text'])

            # Update button colors
            elif isinstance(widget, tk.Button):
                if widget == self.wipe_btn:
                    widget.configure(bg=self.colors['accent'], fg='white')
                elif widget == self.browse_btn:
                    widget.configure(bg=self.colors['secondary'], fg='white')
                elif widget == self.cancel_btn:
                    widget.configure(bg=self.colors['dark'], fg='white')
                elif widget == self.dark_mode_btn:
                    widget.configure(bg=self.colors['secondary'], fg='white')

            # Update entry colors
            elif isinstance(widget, tk.Entry):
                if self.is_dark_mode:
                    widget.configure(bg=self.colors['darker'], fg=self.colors['light'],
                                   insertbackground=self.colors['light'],
                                   selectbackground=self.colors['secondary'],
                                   selectforeground='white')
                else:
                    widget.configure(bg='white', fg=self.colors['text'],
                                   insertbackground=self.colors['text'],
                                   selectbackground=self.colors['secondary'],
                                   selectforeground='white')

            # Update checkbutton colors
            elif isinstance(widget, tk.Checkbutton):
                widget.configure(bg=self.colors['light'], fg=self.colors['text'],
                               selectcolor=self.colors['secondary'])

        except:
            pass

        # Update progress bar styling for theme changes
        if hasattr(self, 'progress_bar'):
            style = ttk.Style()
            style.configure("Horizontal.TProgressbar",
                           thickness=25,
                           background=self.colors['success'],  # GREEN color for progress
                           troughcolor=self.colors['light'],
                           borderwidth=2,
                           lightcolor=self.colors['success'],
                           darkcolor=self.colors['success'])

        # Recursively update children
        for child in widget.winfo_children():
            self.update_widget_colors(child)

    def create_professional_ui(self):
        # Main container with professional styling
        main_frame = tk.Frame(self.root, bg=self.colors['bg'], padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Professional header
        self.create_header_section(main_frame)

        # Target selection section
        self.create_target_section(main_frame)

        # Options section
        self.create_options_section(main_frame)

        # Progress section
        self.create_progress_section(main_frame)

        # Status section
        self.create_status_section(main_frame)

        # Professional button section (prominent placement)
        self.create_button_section(main_frame)

    def create_header_section(self, parent):
        header_frame = tk.Frame(parent, bg=self.colors['primary'], relief='raised', bd=2)
        header_frame.pack(fill=tk.X, pady=(0, 20))

        # Professional title with icon and dark mode button
        title_frame = tk.Frame(header_frame, bg=self.colors['primary'])
        title_frame.pack(pady=15)

        # Icon label
        try:
            icon_img = tk.PhotoImage(file='app_icon.png')
            icon_img = icon_img.subsample(8, 8)  # Resize icon
            icon_label = tk.Label(title_frame, image=icon_img, bg=self.colors['primary'])
            icon_label.image = icon_img
            icon_label.pack(side=tk.LEFT, padx=(0, 10))
        except:
            # Fallback to text icon
            icon_label = tk.Label(title_frame, text="🔒", font=("Arial", 24),
                                bg=self.colors['primary'], fg=self.colors['light'])
            icon_label.pack(side=tk.LEFT, padx=(0, 10))

        title_text = tk.Label(title_frame, text="SECURE DATA WIPER PRO",
                            font=("Arial", 16, "bold"), bg=self.colors['primary'],
                            fg=self.colors['light'])
        title_text.pack(side=tk.LEFT)

        # Dark mode toggle button
        self.dark_mode_btn = tk.Button(title_frame, text="🌙 Dark Mode", font=("Arial", 9, "bold"),
                                     bg=self.colors['secondary'], fg='white', relief='raised', bd=1,
                                     padx=10, pady=3, command=self.toggle_dark_mode,
                                     activebackground=self.colors['primary'], activeforeground='white')
        self.dark_mode_btn.pack(side=tk.RIGHT, padx=(10, 0))

        # Professional subtitle
        subtitle = tk.Label(header_frame, text="Professional Data Destruction Tool - NIST SP 800-88 Compliant",
                          font=("Arial", 8), bg=self.colors['primary'], fg=self.colors['light'])
        subtitle.pack(pady=(0, 10))

    def create_target_section(self, parent):
        target_frame = tk.Frame(parent, bg=self.colors['bg'])
        target_frame.pack(fill=tk.X, pady=(0, 15))

        # Professional section label
        section_label = tk.Label(target_frame, text="📁 TARGET SELECTION",
                               font=("Arial", 10, "bold"), bg=self.colors['bg'],
                               fg=self.colors['primary'])
        section_label.pack(anchor=tk.W, pady=(0, 8))

        # Professional input container
        input_frame = tk.Frame(target_frame, bg=self.colors['light'], relief='groove', bd=1)
        input_frame.pack(fill=tk.X, pady=(0, 5))

        # Target label
        target_label = tk.Label(input_frame, text="Directory to Wipe:",
                              font=("Arial", 9, "bold"), bg=self.colors['light'],
                              fg=self.colors['text'])
        target_label.pack(anchor=tk.W, padx=10, pady=(10, 5))

        # Entry and button container
        entry_container = tk.Frame(input_frame, bg=self.colors['light'])
        entry_container.pack(fill=tk.X, padx=10, pady=(0, 10))

        # Set initial colors based on current theme
        entry_bg = self.colors['darker'] if self.is_dark_mode else 'white'
        entry_fg = self.colors['light'] if self.is_dark_mode else self.colors['text']
        insert_color = self.colors['light'] if self.is_dark_mode else self.colors['text']

        self.target_entry = tk.Entry(entry_container, font=("Arial", 10),
                                   bg=entry_bg, fg=entry_fg,
                                   insertbackground=insert_color,
                                   relief='flat', bd=1, highlightthickness=1,
                                   highlightbackground=self.colors['secondary'],
                                   selectbackground=self.colors['secondary'],
                                   selectforeground='white')
        self.target_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))

        # Professional browse button
        self.browse_btn = tk.Button(entry_container, text="Browse", font=("Arial", 9, "bold"),
                                  bg=self.colors['secondary'], fg='white', relief='raised', bd=1,
                                  padx=15, pady=3, command=self.browse_target,
                                  activebackground=self.colors['primary'], activeforeground='white')
        self.browse_btn.pack(side=tk.RIGHT)

    def create_options_section(self, parent):
        options_frame = tk.Frame(parent, bg=self.colors['bg'])
        options_frame.pack(fill=tk.X, pady=(0, 15))

        # Professional section label
        section_label = tk.Label(options_frame, text="⚙️ WIPE OPTIONS",
                               font=("Arial", 10, "bold"), bg=self.colors['bg'],
                               fg=self.colors['primary'])
        section_label.pack(anchor=tk.W, pady=(0, 8))

        # Professional options container
        options_container = tk.Frame(options_frame, bg=self.colors['light'], relief='groove', bd=1)
        options_container.pack(fill=tk.X)

        # Wipe method
        method_frame = tk.Frame(options_container, bg=self.colors['light'])
        method_frame.pack(fill=tk.X, padx=10, pady=8)

        method_label = tk.Label(method_frame, text="Wipe Method:",
                              font=("Arial", 9, "bold"), bg=self.colors['light'],
                              fg=self.colors['text'])
        method_label.pack(anchor=tk.W)

        self.method_var = tk.StringVar(value="DoD 5220.22-M (3 passes)")
        self.method_combo = ttk.Combobox(method_frame, textvariable=self.method_var,
                                       values=["DoD 5220.22-M (3 passes)", "Gutmann (35 passes)", "Single Pass"],
                                       state="readonly", font=("Arial", 9))
        self.method_combo.pack(anchor=tk.W, pady=(3, 0))

        # Certificate option
        cert_frame = tk.Frame(options_container, bg=self.colors['light'])
        cert_frame.pack(fill=tk.X, padx=10, pady=(5, 8))

        self.cert_var = tk.BooleanVar(value=True)
        self.cert_check = tk.Checkbutton(cert_frame, text="📄 Generate Digital Certificate",
                                       variable=self.cert_var, font=("Arial", 9, "bold"),
                                       bg=self.colors['light'], fg=self.colors['text'],
                                       selectcolor=self.colors['secondary'], activebackground=self.colors['light'],
                                       activeforeground=self.colors['text'])
        self.cert_check.pack(anchor=tk.W)

    def create_progress_section(self, parent):
        progress_frame = tk.Frame(parent, bg=self.colors['bg'])
        progress_frame.pack(fill=tk.X, pady=(0, 15))

        # Professional section label
        section_label = tk.Label(progress_frame, text="📊 PROGRESS",
                               font=("Arial", 10, "bold"), bg=self.colors['bg'],
                               fg=self.colors['primary'])
        section_label.pack(anchor=tk.W, pady=(0, 8))

        # Professional progress container
        progress_container = tk.Frame(progress_frame, bg=self.colors['light'], relief='groove', bd=1)
        progress_container.pack(fill=tk.X)

        # Progress bar with professional styling
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(progress_container, variable=self.progress_var,
                                          maximum=100, mode='determinate')
        self.progress_bar.pack(fill=tk.X, padx=10, pady=15)

        # Style the progress bar with GREEN color as requested
        style = ttk.Style()
        style.configure("Horizontal.TProgressbar",
                       thickness=25,
                       background=self.colors['success'],  # GREEN color for progress
                       troughcolor=self.colors['light'],
                       borderwidth=2,
                       lightcolor=self.colors['success'],
                       darkcolor=self.colors['success'])

    def create_status_section(self, parent):
        status_frame = tk.Frame(parent, bg=self.colors['bg'])
        status_frame.pack(fill=tk.X, pady=(0, 10))

        # Professional status container
        status_container = tk.Frame(status_frame, bg=self.colors['light'], relief='groove', bd=1)
        status_container.pack(fill=tk.X)

        self.status_label = tk.Label(status_container, text="✅ Ready to securely wipe data",
                                   font=("Arial", 10, "bold"), bg=self.colors['light'],
                                   fg=self.colors['success'])
        self.status_label.pack(pady=12)

    def create_button_section(self, parent):
        # Professional button container - prominently placed
        button_frame = tk.Frame(parent, bg=self.colors['bg'])
        button_frame.pack(fill=tk.X, pady=(10, 0))

        # Professional button container with emphasis
        button_container = tk.Frame(button_frame, bg=self.colors['bg'])
        button_container.pack(pady=5)

        # MAIN WIPE BUTTON - Made very prominent and professional
        self.wipe_btn = tk.Button(button_container, text="🗑️ START SECURE WIPE",
                                font=("Arial", 12, "bold"), bg=self.colors['accent'],
                                fg='white', relief='raised', bd=3, padx=25, pady=12,
                                command=self.start_wipe, width=20,
                                activebackground=self.colors['primary'], activeforeground='white')

        # CANCEL BUTTON - Professional styling
        self.cancel_btn = tk.Button(button_container, text="❌ CANCEL",
                                  font=("Arial", 10, "bold"), bg=self.colors['dark'],
                                  fg='white', relief='raised', bd=2, padx=20, pady=8,
                                  command=self.cancel_wipe, state=tk.DISABLED,
                                  activebackground=self.colors['primary'], activeforeground='white')

        # Pack buttons prominently
        self.wipe_btn.pack(side=tk.LEFT, padx=(0, 15))
        self.cancel_btn.pack(side=tk.LEFT)

    def browse_target(self):
        target = filedialog.askdirectory(title="Select directory to wipe")
        if target:
            self.target_entry.delete(0, tk.END)
            self.target_entry.insert(0, target)

    def start_wipe(self):
        target = self.target_entry.get().strip()
        if not target:
            messagebox.showerror("Error", "Please select a target directory.")
            return

        if not os.path.exists(target):
            messagebox.showerror("Error", "Selected target does not exist.")
            return

        # Confirmation dialog
        if not messagebox.askyesno("Confirm Wipe",
                                  f"This will permanently erase all data in:\n{target}\n\nAre you sure?"):
            return

        # Disable buttons and initialize progress
        self.wipe_btn.config(state=tk.DISABLED)
        self.cancel_btn.config(state=tk.NORMAL)
        self.progress_var.set(0)  # Start at 0%
        self.status_label.config(text="🔄 Secure wipe in progress...", fg=self.colors['warning'])

        # Force progress bar to show initial state
        self.root.update_idletasks()

        # Start wipe in thread
        self.wipe_thread = threading.Thread(target=self.perform_wipe, args=(target,))
        self.wipe_thread.start()

    def perform_wipe(self, target):
        try:
            # Determine wipe method
            method = self.method_var.get()
            if "DoD" in method:
                passes = 3
            elif "Gutmann" in method:
                passes = 35
            else:
                passes = 1

            self.wiper.passes = passes

            # Perform wipe
            success = self.wiper.wipe_directory(target, self.update_progress)

            if success:
                self.root.after(0, lambda: self.status_label.config(text="✅ Wipe completed successfully!", fg=self.colors['success']))

                # Generate certificate if requested
                if self.cert_var.get():
                    self.generate_certificates(target, method)
            else:
                self.root.after(0, lambda: self.status_label.config(text="❌ Wipe failed!", fg=self.colors['accent']))

        except Exception as e:
            self.root.after(0, lambda: self.status_label.config(text=f"❌ Error: {str(e)}", fg=self.colors['accent']))
        finally:
            self.root.after(0, self.reset_buttons)

    def update_progress(self, progress):
        # Update progress bar with smooth animation
        current_value = self.progress_var.get()
        target_value = progress * 100

        # Smooth progress animation
        if target_value > current_value:
            increment = (target_value - current_value) / 10
            for i in range(10):
                self.root.after(i * 50, lambda val=current_value + increment * (i + 1): self.progress_var.set(min(val, target_value)))
        else:
            self.root.after(0, lambda: self.progress_var.set(target_value))

    def generate_certificates(self, target, method):
        try:
            # Create certificates directory if it doesn't exist
            cert_dir = "certificates"
            if not os.path.exists(cert_dir):
                os.makedirs(cert_dir)

            base_name = os.path.basename(target) or "root"
            json_path = os.path.join(cert_dir, f"wipe_certificate_{base_name}.json")
            pdf_path = os.path.join(cert_dir, f"wipe_certificate_{base_name}.pdf")

            self.cert_gen.generate_json_certificate(target, method, json_path)
            self.cert_gen.generate_pdf_certificate(target, method, pdf_path)

            messagebox.showinfo("Certificates Generated",
                              f"Certificates saved in '{cert_dir}' folder:\n{os.path.basename(json_path)}\n{os.path.basename(pdf_path)}")
        except Exception as e:
            messagebox.showwarning("Certificate Error", f"Failed to generate certificates: {e}")

    def cancel_wipe(self):
        # Note: Cancellation is not implemented in this prototype for safety
        messagebox.showinfo("Cancel", "Cancellation not implemented in this prototype.")

    def reset_buttons(self):
        self.wipe_btn.config(state=tk.NORMAL, text="🗑️ START SECURE WIPE")
        self.cancel_btn.config(state=tk.DISABLED)

if __name__ == "__main__":
    root = tk.Tk()
    app = ProfessionalDataWiperApp(root)
    root.mainloop()