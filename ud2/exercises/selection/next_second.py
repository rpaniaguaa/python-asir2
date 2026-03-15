h = int(input("Introduce las horas: "))
min = int(input("Introduce los minutos: "))
seg = int(input("Introduce los segundos: "))

def one_more_seg(h,min,seg):
    if (h >= 0 and h <= 23) and (min >= 0 and min <= 59) and (seg >= 0 and seg <= 59):
        seg+=1
        if (seg == 60):
            min+=1
            seg=0

        if (min == 60):
            h+=1
            min=0

        if (h == 24):
            h = 0
            
        return f"{h:02}:{min:02}:{seg:02}"
    else:
        return "La hora introducida no es correcta"

print(one_more_seg(h,min,seg))

     
