import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from tkinter.font import Font
from PIL import Image, ImageOps, ImageTk
import numpy as np
from keras.models import load_model
import time
from fpdf import FPDF
import re
import os  # For creating report folder

# Load model and labels
model = load_model("model/saved_model/retina_model.h5", compile=False)
class_names = open("labels.txt", "r").readlines()

# Retina disease details dictionary
disease_info = {
    "Diabetic Retinopathy": {
        "Description": "🩺 A diabetes complication that damages blood vessels in the retina.",
        "Causes": "🍬 Prolonged high blood sugar damaging retinal vessels.",
        "Treatment": "💉 Blood sugar control, laser therapy, anti-VEGF injections.",
        "Tips": "✅ Regular eye exams, maintain healthy sugar levels, manage blood pressure.",
        "Doctor": "Endocrinologist, Ophthalmologist",
        "Severity": "High risk of vision loss if untreated.",
        "Link": "https://www.aao.org/eye-health/diseases/what-is-diabetic-retinopathy"
    },
    "Glaucoma": {
        "Description": "🧿 A condition that harms the optic nerve, usually due to high eye pressure.",
        "Causes": "⚠️ Increased intraocular pressure, genetics, injuries.",
        "Treatment": "👁️ Eye drops, laser therapy, surgery.",
        "Tips": "✅ Routine check-ups, use prescribed eye drops, avoid eye trauma.",
        "Doctor": "Ophthalmologist",
        "Severity": "Can cause irreversible blindness.",
        "Link": "https://www.glaucoma.org/"
    },
    "Cataract": {
        "Description": "☁️ Clouding of the eye lens leading to blurred vision.",
        "Causes": "⏳ Aging, trauma, radiation, or genetics.",
        "Treatment": "🔍 Lens replacement surgery.",
        "Tips": "✅ Protect from UV rays, avoid smoking, control diabetes.",
        "Doctor": "Ophthalmologist",
        "Severity": "Generally curable with surgery.",
        "Link": "https://www.aao.org/eye-health/diseases/what-are-cataracts"
    },
    "Normal": {
        "Description": "🎉 Healthy retina detected. No issues found.",
        "Causes": "N/A",
        "Treatment": "None required.",
        "Tips": "✅ Keep up regular eye exams and healthy habits.",
        "Doctor": "None",
        "Severity": "No risk detected.",
        "Link": "https://www.aao.org/eye-health"
    }
}

disease_severity = {
    "Diabetic Retinopathy": 90,
    "Glaucoma": 80,
    "Cataract": 50,
    "Normal": 0
}

class RetinaClassifierApp:
    def __init__(self, root):
        self.root = root
        self.setup_window()
        self.create_styles()
        self.create_widgets()
        self.displayed_img = None
        self.image_path = None
        self.prediction = None
        self.confidence = None
        self.show_instructions()

    def setup_window(self):
        self.root.title("👁 Retina Disease Classifier")
        self.root.geometry("1000x800")
        self.root.configure(bg="#f0f4f8")
        self.root.resizable(True, True)
        self.root.minsize(900, 700)

    def create_styles(self):
        self.title_font = Font(family="Helvetica", size=24, weight="bold")
        self.button_font = Font(family="Arial", size=12, weight="bold")
        self.result_font = Font(family="Arial", size=13)

        self.style = ttk.Style()
        self.style.configure("TFrame", background="#f0f4f8")
        self.style.configure("TLabel", background="#f0f4f8", font=self.result_font)
        self.style.configure("TButton", font=self.button_font, padding=6)
        self.style.configure("Horizontal.TProgressbar", thickness=20,
                             troughcolor="#e0e6ed", background="#4CAF50")

    def create_widgets(self):
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill="both", expand=True, padx=20, pady=10)

        header_frame = ttk.Frame(main_frame)
        header_frame.pack(fill="x", pady=(0, 10))

        tk.Label(header_frame, text="👁 Retina Classifier", font=self.title_font,
                 bg="#f0f4f8", fg="#2c3e50").pack(side="left")

        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill="x", pady=10)

        self.create_button(button_frame, "Select Image", "#3498db", self.select_image).pack(side="left", padx=5)
        self.create_button(button_frame, "Clear", "#e74c3c", self.clear).pack(side="left", padx=5)
        self.create_button(button_frame, "Save Report", "#2ecc71", self.save_pdf_report).pack(side="left", padx=5)

        content_frame = ttk.Frame(main_frame)
        content_frame.pack(fill="both", expand=True)

        img_container = ttk.Frame(content_frame, relief="sunken", borderwidth=1)
        img_container.pack(side="left", fill="both", expand=True, padx=(0, 10))

        self.canvas = tk.Canvas(img_container, bg="#e0e6ed", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.img_on_canvas = self.canvas.create_image(0, 0, anchor="nw", tags="IMG")
        self.canvas.bind("<Configure>", self.resize_image)

        result_frame = ttk.LabelFrame(content_frame, text=" 📝 Analysis Results ", padding=10)
        result_frame.pack(side="left", fill="both", expand=True)

        self.result_text = tk.StringVar()
        self.result_label = ttk.Label(result_frame, textvariable=self.result_text,
                                      font=self.result_font, justify="left", anchor="nw")
        self.result_label.pack(anchor="nw", fill="both", expand=True)

        confidence_frame = ttk.Frame(result_frame)
        confidence_frame.pack(fill="x", pady=(10, 0))

        ttk.Label(confidence_frame, text="Confidence:").pack(side="left")
        self.progress = ttk.Progressbar(confidence_frame, orient="horizontal",
                                        length=300, mode="determinate", style="Horizontal.TProgressbar")
        self.progress.pack(side="left", padx=10, fill="x", expand=True)
        self.confidence_value = ttk.Label(confidence_frame, text="0%")
        self.confidence_value.pack(side="left")

        critical_frame = ttk.Frame(result_frame)
        critical_frame.pack(fill="x", pady=(10, 0))

        ttk.Label(critical_frame, text="⚠️ Critical Level:").pack(side="left")
        self.critical_bar = ttk.Progressbar(critical_frame, orient="horizontal",
                                            length=300, mode="determinate", style="Horizontal.TProgressbar")
        self.critical_bar.pack(side="left", padx=10, fill="x", expand=True)
        self.critical_value = ttk.Label(critical_frame, text="0%")
        self.critical_value.pack(side="left")

    def create_button(self, parent, text, color, command):
        return tk.Button(parent, text=text, command=command, font=self.button_font,
                         bg=color, fg="white", padx=15, pady=5, bd=0, relief="ridge",
                         activebackground=self.darken_color(color, 0.9), cursor="hand2",
                         activeforeground="white")

    def darken_color(self, hex_color, factor):
        hex_color = hex_color.lstrip('#')
        rgb = [int(hex_color[i:i+2], 16) for i in (0, 2, 4)]
        darker = tuple(int(c * factor) for c in rgb)
        return "#%02x%02x%02x" % darker

    def resize_image(self, event=None):
        if not hasattr(self, 'original_img'):
            return
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()
        if canvas_width <= 1 or canvas_height <= 1:
            return
        img_ratio = self.original_img.width / self.original_img.height
        canvas_ratio = canvas_width / canvas_height
        if canvas_ratio > img_ratio:
            new_height = canvas_height
            new_width = int(new_height * img_ratio)
        else:
            new_width = canvas_width
            new_height = int(new_width / img_ratio)
        resized_img = self.original_img.resize((new_width, new_height), Image.Resampling.LANCZOS)
        self.displayed_img = ImageTk.PhotoImage(resized_img)
        self.canvas.itemconfig(self.img_on_canvas, image=self.displayed_img)
        self.canvas.config(scrollregion=self.canvas.bbox("all"))

    def predict(self, img_path):
        image = Image.open(img_path).convert("RGB")
        image = ImageOps.fit(image, (224, 224), Image.Resampling.LANCZOS)
        image_array = np.asarray(image).astype(np.float32)
        normalized_image_array = (image_array / 127.5) - 1
        data = np.ndarray(shape=(1, 224, 224, 3), dtype=np.float32)
        data[0] = normalized_image_array
        prediction = model.predict(data)
        index = np.argmax(prediction)
        class_name = class_names[index].strip()
        confidence_score = prediction[0][index]
        return class_name, confidence_score

    def animate_progress(self, bar, target):
        for i in range(0, int(target)+1, 2):
            bar["value"] = i
            self.root.update()
            time.sleep(0.01)

    def clear(self):
        self.canvas.itemconfig(self.img_on_canvas, image='')
        self.original_img = None
        self.displayed_img = None
        self.result_text.set("")
        self.progress["value"] = 0
        self.critical_bar["value"] = 0
        self.confidence_value.config(text="0%")
        self.critical_value.config(text="0%")
        self.image_path = None
        self.prediction = None
        self.confidence = None

    def select_image(self):
        filetypes = [("Image Files", "*.png *.jpg *.jpeg *.bmp"), ("All Files", "*.*")]
        self.image_path = filedialog.askopenfilename(title="Select Retina Image", filetypes=filetypes)
        if not self.image_path:
            return
        try:
            self.original_img = Image.open(self.image_path)
            self.resize_image()
            self.prediction, self.confidence = self.predict(self.image_path)

            disease_detail = disease_info.get(self.prediction, {})

            result_str = (
                f"🔍 Prediction: {self.prediction}\n"
                f"🎯 Confidence: {self.confidence*100:.2f}%\n\n"
                f"📄 Description:\n   {disease_detail['Description']}\n\n"
                f"💡 Causes:\n   {disease_detail['Causes']}\n\n"
                f"💊 Treatment:\n   {disease_detail['Treatment']}\n\n"
                f"✔️ Tips:\n   {disease_detail['Tips']}\n\n"
                f"👨‍⚕️ Doctor Recommendation:\n   {disease_detail['Doctor']}\n\n"
                f"⚠️ Severity Level:\n   {disease_detail['Severity']}\n\n"
                f"🌐 Trusted Link:\n   {disease_detail['Link']}\n"
            )
            self.result_text.set(result_str)

            confidence_percent = self.confidence * 100
            self.animate_progress(self.progress, confidence_percent)
            self.confidence_value.config(text=f"{confidence_percent:.1f}%")

            severity_level = disease_severity.get(self.prediction, 0)
            self.animate_progress(self.critical_bar, severity_level)
            self.critical_value.config(text=f"{severity_level}%")

        except Exception as e:
            messagebox.showerror("Error", f"Failed to process image:\n{str(e)}", parent=self.root)

    def save_pdf_report(self):
        if not self.prediction or self.confidence is None:
            messagebox.showwarning("Warning", "Please select and analyze an image first!")
            return

        info = disease_info.get(self.prediction, {})
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)
        pdf.cell(200, 10, txt="Retina Report", ln=True, align='C')
        pdf.ln(10)

        def remove_emojis(text):
            return re.sub(r'[^\x00-\x7F]+', '', text)

        description = remove_emojis(info.get('Description'))
        causes = remove_emojis(info.get('Causes'))
        treatment = remove_emojis(info.get('Treatment'))
        tips = remove_emojis(info.get('Tips'))
        doctor = remove_emojis(info.get('Doctor'))
        severity = remove_emojis(info.get('Severity'))
        link = remove_emojis(info.get('Link'))

        pdf.multi_cell(0, 10, txt=f"Prediction: {self.prediction}\nConfidence: {self.confidence*100:.2f}%\n\nDescription: {description}\nCauses: {causes}\nTreatment: {treatment}\nTips: {tips}\n\nDoctor: {doctor}\nSeverity: {severity}\nLink: {link}")

        # Create report folder if not exist
        if not os.path.exists("report"):
            os.makedirs("report")

        report_path = os.path.join("report", "retina_report.pdf")
        pdf.output(report_path)
        messagebox.showinfo("Report Saved", f"PDF Report saved successfully at:\n{report_path}")

    def show_instructions(self):
        msg = "1️⃣ Click 'Select Image' to load a retina image.\n2️⃣ View diagnosis.\n3️⃣ Click 'Save Report' to generate PDF in 'report/' folder."
        messagebox.showinfo("Instructions", msg)

if __name__ == "__main__":
    root = tk.Tk()
    app = RetinaClassifierApp(root)
    root.mainloop()
