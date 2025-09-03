import tkinter as tk
from tkinter import messagebox

def generate_code():
    # Recoger datos del formulario
    app_name = entry_name.get()
    app_description = entry_description.get()
    app_type = entry_type.get()
    audience = entry_audience.get()
    language = entry_language.get()
    features = entry_features.get().split(',')
    theme = entry_theme.get()
    dark_mode = entry_dark_mode.get().lower()
    auth = entry_auth.get()
    privacy = entry_privacy.get()
    data_type = entry_data_type.get()
    database = entry_database.get()
    business_model = entry_model.get()
    platforms = entry_platforms.get()
    launch_date = entry_launch.get()
    long_description = text_long_description.get("1.0", tk.END).strip()

    # Estilo visual
    bg_color = "black" if dark_mode == "yes" else "white"
    fg_color = "white" if dark_mode == "yes" else "black"

    # Generar código Tkinter
    code = f"import tkinter as tk\n\n"
    code += f"window = tk.Tk()\n"
    code += f"window.title('{app_name}')\n"
    code += f"window.configure(bg='{bg_color}')\n\n"

    code += f"# App Description\n"
    code += f"tk.Label(window, text='Description:', fg='{fg_color}', bg='{bg_color}').pack(pady=5)\n"
    code += f"tk.Label(window, text='{long_description}', wraplength=400, justify='left', fg='{fg_color}', bg='{bg_color}').pack(pady=5)\n\n"

    code += f"# Key Features\n"
    for i, feature in enumerate(features):
        code += f"tk.Label(window, text='Feature {i+1}: {feature.strip()}', fg='{fg_color}', bg='{bg_color}').pack(pady=2)\n"

    code += f"\n# Metadata\n"
    code += f"tk.Label(window, text='Type: {app_type}', fg='{fg_color}', bg='{bg_color}').pack()\n"
    code += f"tk.Label(window, text='Audience: {audience}', fg='{fg_color}', bg='{bg_color}').pack()\n"
    code += f"tk.Label(window, text='Language: {language}', fg='{fg_color}', bg='{bg_color}').pack()\n"
    code += f"tk.Label(window, text='Authentication: {auth}', fg='{fg_color}', bg='{bg_color}').pack()\n"
    code += f"tk.Label(window, text='Privacy: {privacy}', fg='{fg_color}', bg='{bg_color}').pack()\n"
    code += f"tk.Label(window, text='Data Type: {data_type}', fg='{fg_color}', bg='{bg_color}').pack()\n"
    code += f"tk.Label(window, text='Database: {database}', fg='{fg_color}', bg='{bg_color}').pack()\n"
    code += f"tk.Label(window, text='Business Model: {business_model}', fg='{fg_color}', bg='{bg_color}').pack()\n"
    code += f"tk.Label(window, text='Platforms: {platforms}', fg='{fg_color}', bg='{bg_color}').pack()\n"
    code += f"tk.Label(window, text='Launch Date: {launch_date}', fg='{fg_color}', bg='{bg_color}').pack()\n"

    code += f"\nwindow.mainloop()"

    # Mostrar el código generado
    messagebox.showinfo("Generated Tkinter Code of Info", code)
    # Abrimos (o creamos) el archivo en modo escritura
    archivo = open("info_code.py", "w")
    
    # Escribimos contenido en el archivo
    archivo.write(code)
    
    # Cerramos el archivo para guardar los cambios
    archivo.close()


# Interfaz principal
window = tk.Tk()
window.title("AI Tkinter App Generator")
window.attributes("-fullscreen", True)

def create_entry(label_text):
    tk.Label(window, text=label_text).pack()
    entry = tk.Entry(window, width=50)
    entry.pack()
    return entry

entry_name = create_entry("App Name")
entry_description = create_entry("Short Description")
entry_type = create_entry("Type of App (web, mobile, etc.)")
entry_audience = create_entry("Target Audience")
entry_language = create_entry("Main Language")
entry_features = create_entry("Key Features (comma-separated)")
entry_theme = create_entry("Color Theme")
entry_dark_mode = create_entry("Dark Mode? (yes/no)")
entry_auth = create_entry("Authentication Type")
entry_privacy = create_entry("Privacy Measures")
entry_data_type = create_entry("Type of Data Stored")
entry_database = create_entry("Preferred Database")
entry_model = create_entry("Business Model")
entry_platforms = create_entry("Launch Platforms")
entry_launch = create_entry("Estimated Launch Date")

tk.Label(window, text="Detailed Description").pack()
text_long_description = tk.Text(window, height=6, width=60)
text_long_description.pack()

tk.Button(window, text="Generate Tkinter Code", command=generate_code).pack(pady=10)

window.mainloop()


