def draw_rectangle(width, height):

    print("|" + "-" * width + "|")
    for x in range(height):
        print("|" + " " * width + "|")
        print("|" + "-" * width + "|")

draw_rectangle(10, 1)