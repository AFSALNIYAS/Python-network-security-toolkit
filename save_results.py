def save_txt(filename, data):
    with open(filename, "a") as f:
        f.write(data + "\n")
