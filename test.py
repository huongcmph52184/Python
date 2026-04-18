def tao_sp(**kwargs):
    ten = kwargs.get("ten")
    gia = kwargs.get("gia")

    
    if ten is None or gia is None:
        print("Thiếu thông tin sản phẩm")
        return


    print("Tên:", ten)
    print("Giá:", gia)


tao_sp(ten="laptop")