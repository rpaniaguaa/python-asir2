
class Timer:
    def __init__(self,seg):
        self.seg = seg
        self.reset_seg = seg

    def tick(self):
        self.seg-=1

    def reset(self):
        self.seg = self.reset_seg

    def add(self,segs):
        self.seg+=segs

    def __str__(self):
        residuo_segs = self.seg % 60
        m = self.seg // 60
        residuo_min = m % 60
        h = m // 60
        return f"{h:02d}:{residuo_min:02d}:{residuo_segs:02d}"       


if __name__ == '__main__':

    countdown = Timer(9500)

    countdown.add(20)
    print(countdown)

    countdown.tick()
    print(countdown)

    countdown.reset()
    print(countdown)





