import flet as ft
import csv
import os

def main(page: ft.Page):
    # --- Page Setup (New Color Scheme) ---
    page.title = "ระบบฟอร์มรับสมัคร"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.window_width = 450
    page.window_height = 580
    page.bgcolor = "#eaf4ff" # สีพื้นหลังใหม่: ฟ้าอ่อน

    # --- UI Components ---
    # ใช้สีเทาเข้มสำหรับ Label และ Icon เพื่อความสบายตา
    input_theme = {
        "border_radius": 8,
        "border": ft.border.all(1, "#dbeafe"),
        "bgcolor": "#f8fafc",
        "content_padding": ft.padding.symmetric(horizontal=15, vertical=12),
        "label_style": ft.TextStyle(color="#475569"),
        "prefix_style": ft.TextStyle(color="#64748b")
    }

    full_name_field = ft.TextField(
        label="ชื่อ-สกุล",
        prefix_icon=ft.Icons.PERSON,
        **input_theme
    )

    phone_field = ft.TextField(
        label="หมายเลขโทรศัพท์",
        prefix_icon=ft.Icons.PHONE,
        keyboard_type=ft.KeyboardType.PHONE,
        max_length=10,
        **input_theme
    )

    team_name_field = ft.TextField(
        label="ชื่อทีม",
        prefix_icon=ft.Icons.GROUP,
        **input_theme
    )

    # --- Feedback Mechanism ---
    page.snack_bar = ft.SnackBar(content=ft.Text(""), open=False, duration=2500)

    # --- Event Handler ---
    def save_to_csv(e):
        if not all([full_name_field.value, phone_field.value, team_name_field.value]):
            page.snack_bar.content = ft.Text("กรุณากรอกข้อมูลให้ครบทุกช่อง", color="white")
            page.snack_bar.bgcolor = "#ef4444" # Red
            page.snack_bar.open = True
            page.update()
            return

        filename = "registrations.csv"
        header = ["ชื่อ-สกุล", "หมายเลขโทรศัพท์", "ชื่อทีม"]
        data_row = [full_name_field.value, phone_field.value, team_name_field.value]
        file_exists = os.path.exists(filename)

        try:
            with open(filename, mode='a', newline='', encoding='utf-8-sig') as file:
                writer = csv.writer(file)
                if not file_exists:
                    writer.writerow(header)
                writer.writerow(data_row)

            page.snack_bar.content = ft.Text("บันทึกข้อมูลสำเร็จ!", color="white")
            page.snack_bar.bgcolor = "#22c55e" # Green
            page.snack_bar.open = True
            
            full_name_field.value = ""
            phone_field.value = ""
            team_name_field.value = ""
            full_name_field.focus()

        except Exception as ex:
            page.snack_bar.content = ft.Text(f"เกิดข้อผิดพลาด: {ex}", color="white")
            page.snack_bar.bgcolor = "#ef4444" # Red
        
        page.snack_bar.open = True
        page.update()

    # --- Layout ---
    save_button = ft.ElevatedButton(
        text="บันทึกข้อมูล",
        icon=ft.Icons.SAVE,
        on_click=save_to_csv,
        width=380,
        height=50,
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=8),
            bgcolor="#3b82f6", # สีปุ่มใหม่: น้ำเงินเข้ม
            color="white",
            padding=ft.padding.all(10),
            text_style=ft.TextStyle(size=16, weight=ft.FontWeight.W_500)
        )
    )

    page.add(
        ft.Container(
            width=420,
            padding=30,
            border_radius=12,
            bgcolor="white", # ฟอร์มสีขาว
            shadow=ft.BoxShadow(
                spread_radius=1,
                blur_radius=15,
                color="shadow",
                offset=ft.Offset(0, 5),
            ),
            content=ft.Column(
                controls=[
                    ft.Text(
                        "ฟอร์มรับสมัคร",
                        size=30,
                        weight=ft.FontWeight.BOLD,
                        color="#1e293b", # สีหัวข้อ: เทาเข้ม
                        text_align=ft.TextAlign.CENTER
                    ),
                    ft.Container(height=20),
                    full_name_field,
                    phone_field,
                    team_name_field,
                    ft.Container(height=30),
                    save_button
                ],
                spacing=15,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            )
        )
    )
    
    page.update()

# --- Run App ---
ft.app(target=main)