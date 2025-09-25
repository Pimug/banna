import cv2
import os

# --- Step 1: โหลดภาพ ---
img = cv2.imread("image1.jpg")


if img is None:
    print("ไม่พบไฟล์ภาพ!")
    exit()

# --- Step 2: แปลงเป็นขาว-ดำ (Gray) ---
gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# --- Step 3: รีไซส์ภาพให้เล็กลง (50%) ---
scale_percent = 50
width = int(gray_img.shape[1] * scale_percent / 100)
height = int(gray_img.shape[0] * scale_percent / 100)
dim = (width, height)
small_gray_img = cv2.resize(gray_img, dim, interpolation=cv2.INTER_AREA)

# --- Step 4: กำหนดโฟลเดอร์บันทึกและนับเลขไฟล์ ---
save_folder = r"C:\Users\pimug\Desktop\imageprocessing\week 4"
base_name = "gray_image_small"
ext = ".jpg"

# หาเลขต่อไป
i = 1
while True:
    output_path = os.path.join(save_folder, f"{base_name}{i}{ext}")
    if not os.path.exists(output_path):
        break
    i += 1

# --- Step 5: บันทึกภาพ ---
cv2.imwrite(output_path, small_gray_img)
print(f"บันทึกภาพเรียบร้อยแล้วเป็น {output_path}")
