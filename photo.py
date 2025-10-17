from guizero import App, Text, Box, Picture

app = App("sưu tầm", width=900, height=750)
box_text = Box(app, width=700, height=65)
text = Text(box_text, "Bộ ảnh sưu tầm",size=28)
bigbox = Box(app ,width=750, height=700, layout="grid")
pic = ["1.png", "2.png", "3.png", "4.jpg", "5.png", "6.jpg", "7.jpg", "8.png", "9.gif"]
vitri = [[0,0], [0,1], [0,2], [1,0], [1,1], [1,2], [2,0], [2,1], [2,2]]
n = 0
cot = 0
hang = 0
for _ in pic:
    n +=1
    box = Box(bigbox, width=240,height=210, grid=[cot, hang], border=True)
    Picture(box, image=_, width=220,height=170)
    Text(box, f"Hình {n}", size=14)
    cot += 1
    if cot >= 3:
        cot = 0
        hang += 1
app.display()