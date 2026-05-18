print("     HỆ THỐNG SÀNG LỌC TIỀN PHẪU THUẬT     ")
tuoi = int(input("Nhập tuổi bệnh nhân (năm): "))
huyet_ap = int(input("Nhập huyết áp tâm thu (mmHg): "))
duong_huyet = int(input("Nhập đường huyết (mg/dL): "))

if tuoi < 0 or huyet_ap < 0 or duong_huyet < 0:
    print("LỖI: Dữ liệu nhập vào không hợp lệ (Chỉ số không thể là số âm).")
    print("Vui lòng kiểm tra lại thiết bị đo hoặc thao tác nhập liệu!")
else:
    if tuoi < 75:
        if 90 <= huyet_ap <= 140:
            
            if duong_huyet < 150:
                print("KẾT LUẬN: ĐỦ ĐIỀU KIỆN PHẪU THUẬT.")
                print("Bệnh nhân đạt chuẩn 3/3 chỉ số sinh hiệu an toàn.")
                
            else:
                print("KẾT LUẬN: TỪ CHỐI PHẪU THUẬT.")
                print(f"Lý do: Đường huyết ({duong_huyet} mg/dL) vượt mức an toàn (< 150).")
                
        else:
            print("KẾT LUẬN: TỪ CHỐI PHẪU THUẬT.")
            print(f"Lý do: Huyết áp ({huyet_ap} mmHg) ngoài ngưỡng an toàn (90 - 140).")
            
    else:
        print("KẾT LUẬN: TỪ CHỐI PHẪU THUẬT.")
        print(f"Lý do: Tuổi bệnh nhân ({tuoi} tuổi) vượt quá mức an toàn phẫu thuật (< 75).")
