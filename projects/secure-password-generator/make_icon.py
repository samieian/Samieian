"""Generate the approved concept 2 lock icon for Windows builds."""
from PIL import Image, ImageDraw

SIZE = 256
S = 4
img = Image.new("RGBA", (SIZE*S, SIZE*S), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
def b(v): return int(v*S)
d.rounded_rectangle((b(9), b(9), b(247), b(247)), radius=b(57),
                    fill="#15112E", outline="#7856C8", width=b(3))
d.rounded_rectangle((b(13), b(13), b(243), b(243)), radius=b(54),
                    outline="#3B2C66", width=b(3))
# Thick rounded shackle in purple
d.arc((b(82), b(47), b(174), b(169)), 180, 360,
      fill="#BC9AFF", width=b(19))
d.line((b(82), b(113), b(82), b(157)), fill="#BC9AFF", width=b(19))
d.line((b(174), b(113), b(174), b(157)), fill="#BC9AFF", width=b(19))
# Face and inset
d.rounded_rectangle((b(57), b(127), b(199), b(214)), radius=b(22),
                    fill="#36245D", outline="#AB80FF", width=b(10))
d.ellipse((b(116), b(152), b(140), b(176)), fill="#E9D7FF")
d.rounded_rectangle((b(123), b(165), b(133), b(192)), radius=b(4), fill="#E9D7FF")
img = img.resize((SIZE, SIZE), Image.Resampling.LANCZOS)
img.save("SecurePass.ico", sizes=[(16,16),(24,24),(32,32),(48,48),(64,64),(128,128),(256,256)])
img.save("SecurePass-icon.png")
print("Generated SecurePass.ico and SecurePass-icon.png")
