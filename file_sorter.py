import os

folder_path = "C:/Users/Acer/Downloads"
#folder_path = "/storage/emulated/0/Download"
def check_duplicate(file_name, folder_path):
    if os.path.exists(folder_path + "/" + file_name):
        return False
    else:
        return True

file_list = os.listdir(folder_path)
# try:
#     file = open("File_List.txt","x")
# except Exception as e:
#     print(e)

#try:
#   file = open("File_List.txt","a")
for file_name in file_list:
    file, ext = os.path.splitext(file_name)
    print("File Name: " + file + "-> Extension: " + ext)
#       file.write(file_name + "\n")
#except FileNotFoundError:
#     print("File not found")
# finally:
#     file.close()

try:
    os.mkdir(folder_path + "/Images")
except FileExistsError:
    print("Folder already exsists")
except PermissionError:
    print("Permission denied")
except Exception as e:
    print("An error occurred: " + str(e))

try:
    os.mkdir(folder_path + "/Documents")
except FileExistsError:
    print("Folder already exsists")
except PermissionError:
    print("Permission denied")
except Exception as e:
    print("An error occurred: " + str(e))

try:
    os.mkdir(folder_path + "/Zip Files")
except FileExistsError:
    print("Folder already exsists")
except PermissionError:
    print("Permission denied")
except Exception as e:
    print("An error occurred: " + str(e))

try:
    os.mkdir(folder_path + "/Installers")
except FileExistsError:
    print("Folder already exsists")
except PermissionError:
    print("Permission denied")
except Exception as e:
    print("An error occurred: " + str(e))

try:
    os.mkdir(folder_path + "/3D Models")
except FileExistsError:
    print("Folder already exsists")
except PermissionError:
    print("Permission denied")
except Exception as e:
    print("An error occurred: " + str(e))

images = (".jpg",".jpeg",".png",".gif",".bmp",".webp",".tiff",".svg",".ico",".heic")
documents = (".pdf",".txt",".doc",".docx",".odt",".rtf",".xls",".xlsx",".ppt",".pptx")
zips = (".zip",".rar",".7z",".tar",".gz",".bz2",".xz",".iso",".cab",".arj")
installers = (".exe",".msi",".msp",".appx",".appxbundle",".msix",".msixbundle",".deb",".rpm",".pkg")
models = (".3mf",".f3d",".stl",".obj",".fbx",".dae",".blend",".step",".stp",".igs")

file_placed = False
for file_name in file_list:
    file, ext = os.path.splitext(file_name)
    file_placed = False
    for img in images:
        if ext.lower() == img and check_duplicate(file_name, folder_path + "/Images"):
            os.rename(folder_path + "/" + file_name, folder_path + "/Images/" + file_name)
            file_placed = True
            break
    if file_placed:
        continue
    for doc in documents:
        if ext.lower() == doc and check_duplicate(file_name, folder_path + "/Documents"):
            os.rename(folder_path + "/" + file_name, folder_path + "/Documents/" + file_name)
            file_placed = True
            break
    if file_placed:
        continue
    for zip_ext in zips:
        if ext.lower() == zip_ext and check_duplicate(file_name, folder_path + "/Zip Files"):
            os.rename(folder_path + "/" + file_name, folder_path + "/Zip Files/" + file_name)
            file_placed = True
            break
    if file_placed:
        continue
    for ins in installers:
        if ext.lower() == ins and check_duplicate(file_name, folder_path + "/Installers"):
            os.rename(folder_path + "/" + file_name, folder_path + "/Installers/" + file_name)
            file_placed = True
            break
    if file_placed:
        continue
    for model in models:
        if ext.lower() == model and check_duplicate(file_name, folder_path + "/3D Models"):
            os.rename(folder_path + "/" + file_name, folder_path + "/3D Models/" + file_name)
            file_placed = True
            break

