import streamlit as st
from streamlit_autorefresh import st_autorefresh
from PIL import Image, ImageDraw, ImageFont
from datetime import datetime

st_autorefresh(interval=1000, key="clock")
st.set_page_config(page_title="Digital Clock", page_icon="🕰️", layout="centered")
st.title(" 🕰️ Digital Clock")

width, height = 800, 300
radius = 60
border_width = 10
blue = (0, 0, 255)
border_color = (255, 255, 255)

img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
draw = ImageDraw.Draw(img)

draw.rounded_rectangle([(0, 0), (width, height)], radius=radius, fill=border_color)
draw.rounded_rectangle(
    [(border_width, border_width), (width - border_width, height - border_width)],
    radius=radius - 10,
    fill=blue
)

current_time = datetime.now().strftime("%I:%M:%S %p")

try:
    font = ImageFont.truetype("calibri.ttf", 120)
except:
    font = ImageFont.load_default()

bbox = draw.textbbox((0, 0), current_time, font=font)
text_w = bbox[2] - bbox[0]
text_h = bbox[3] - bbox[1]
text_x = (width - text_w) // 2
text_y = (height - text_h) // 2

draw.text((text_x, text_y), current_time, fill="white", font=font)
st.image(img)
