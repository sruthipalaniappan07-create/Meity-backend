import os
import shutil
import hashlib


def list_files(directory):
    a=[]

    try:
        b=os.listdir(directory)

        for x in b:
            y=os.path.join(directory,x)

            if os.path.isfile(y):
                a.append({"name":x,"size":os.path.getsize(y),"modified":os.path.getmtime(y)})

    except:
        print("error")

    return a


def organize_by_extension(directory):

    try:
        for x in os.listdir(directory):

            y=os.path.join(directory,x)

            if os.path.isfile(y):
                z=os.path.splitext(x)[1]

                if z=="":
                    z="other"
                else:
                    z=z[1:]

                os.makedirs(os.path.join(directory,z),exist_ok=True)

                shutil.move(y,os.path.join(directory,z,x))

    except:
        print("error")


def bulk_rename(directory,prefix="",start_index=1):

    try:
        a=os.listdir(directory)
        n=start_index

        for x in a:

            y=os.path.join(directory,x)

            if os.path.isfile(y):
                z=os.path.splitext(x)
                new=prefix+"_"+str(n)+z[1]

                os.rename(y,os.path.join(directory,new))
                n=n+1

    except:
        print("error")


def find_duplicates(directory):

    a={}

    try:
        for x in os.listdir(directory):

            y=os.path.join(directory,x)

            if os.path.isfile(y):

                f=open(y,"rb")
                h=hashlib.md5()

                while True:
                    d=f.read(1024)

                    if d==b"":
                        break

                    h.update(d)

                f.close()

                z=h.hexdigest()

                if z not in a:
                    a[z]=[]

                a[z].append(x)

    except:
        print("error")

    b={}

    for x in a:
        if len(a[x])>1:
            b[x]=a[x]

    return b


def find_empty_files(directory):

    a=[]

    try:
        for x in os.listdir(directory):

            y=os.path.join(directory,x)

            if os.path.isfile(y):
                if os.path.getsize(y)==0:
                    a.append(x)

    except:
        print("error")

    return a


def menu():

    while True:

        print("1 List")
        print("2 Organize")
        print("3 Rename")
        print("4 Duplicates")
        print("5 Empty")
        print("6 Quit")

        x=input("choice: ")

        if x=="1":
            d=input("directory: ")
            print(list_files(d))

        elif x=="2":
            d=input("directory: ")
            organize_by_extension(d)

        elif x=="3":
            d=input("directory: ")
            p=input("prefix: ")
            bulk_rename(d,p)

        elif x=="4":
            d=input("directory: ")
            print(find_duplicates(d))

        elif x=="5":
            d=input("directory: ")
            print(find_empty_files(d))

        elif x=="6":
            break

        else:
            print("wrong")


if __name__=="__main__":
    menu()