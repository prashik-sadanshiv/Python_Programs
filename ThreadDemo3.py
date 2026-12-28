# import threading

# def Demo():
#     print("Inside Demo : ", threading.get_ident())
#     print(threading.active_count())
#     print(threading.current_thread())

    
# def main():

#     print("Inside main : ", threading.get_ident())
#     print(threading.active_count())
#     print(threading.current_thread())

#     t1 = threading.Thread(target=Demo)
#     t1.start()

# if __name__ == "__main__":
#     main()



import threading

def Demo():
    print("Inside Demo : ", threading.get_ident())
    print(threading.active_count())
    print(threading.current_thread())

def main():
    print("Inside main : ", threading.get_ident())
    print(threading.active_count())
    print(threading.current_thread())


if __name__ == "__main__":
    main()
