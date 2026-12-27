import terminalio
from adafruit_display_text import label
import supervisor
import time
import board
import displayio
import adafruit_miniqr


display=board.DISPLAY
board.DISPLAY.width
board.DISPLAY.height

supervisor.status_bar.display = False # hide the top status bar (Wi-Fi etc.)
print("\033[2J\033[H", end="") # clear the screen

bitmap = displayio.Bitmap(320,170,1)
#print(board.DISPLAY.width , board.DISPLAY.height) # to find out the display size
palette = displayio.Palette(1) # create a palette with one color slot
palette[0] = 0xFFC0CB # fill the slot with pink
background = displayio.TileGrid(bitmap, pixel_shader=palette, x= 0 ,y=0 )

group = displayio.Group()
group.append(background)
display.root_group = group

text = label.Label(
    terminalio.FONT,          # built-in font
    text= "My Linkedin: selinameusel",               # my text
    color=0x6F3250,           # text color
    scale=4,                # text size
)

group.append(text)
text.x= 320
text_width = text.bounding_box[2] * text.scale  # width of the text in pixels
text.y = display.height // 2

qr = adafruit_miniqr.QRCode()
qr.add_data(b"https://www.linkedin.com/in/selinameusel")
qr.make()
matrix = qr.matrix          # the grid: matrix[x, y] is True (black) or False (white)
# 2. Build the bitmap with a border
border = 4                                # white border in modules, otherwise phones struggle to scan it
size = matrix.width + 2 * border
qr_bitmap = displayio.Bitmap(size, size, 2)

qr_palette = displayio.Palette(2)
qr_palette[0] = 0xFFC0CB                  # color 0 = pink
qr_palette[1] = 0x6F3250 # color 1 = berry text color

qr_tile = displayio.TileGrid(qr_bitmap, pixel_shader=qr_palette)
qr_group = displayio.Group(scale=4, x=172, y=11)
qr_group.append(qr_tile)
group.append(qr_group)

# 3. Copy the grid into the bitmap
for y in range(matrix.height):
    for x in range(matrix.width):
        if matrix[x, y]:
            qr_bitmap[x + border, y + border] = 1

while True:
    text.y = 85
    text.x = text.x - 1      # how many pixels per frame
    if text.x < -text_width:           # once the text has fully left on the left
        text.x = display.width           # where it starts again
    time.sleep(0.01)            # how long each frame lasts
