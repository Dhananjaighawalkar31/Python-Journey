def outer():
    print("inside outer function")
    def inner():
        print("Inside inner function")
    inner()    

outer()        