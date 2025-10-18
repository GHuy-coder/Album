from guizero import App, Text, Picture, Box

app = App("Album", width=850, height=750)
box_text = Box(app, width=250, height=80)
text = Text(box_text, "Bộ ảnh sưu tầm", size=25)
bigbox = Box(app, width=750, height=700, layout="grid")
pics = ["1.png","2.png","3.png", "4.jpg", "5.png", "6.jpg", "7.jpg", "8.png", "9.gif"]
so = 0
cot = 0
hang = 0
for _ in pics:
    so += 1
    box = Box(bigbox, width=250, height=200, grid=[cot, hang], border=True)
    Picture(box, image=_, width=230, height=170)
    Text(box, f"hình {so}", size=14)
    cot +=1
    if cot >= 3:
        cot = 0
        hang += 1
app.display()