def get_bin_broadcast_address(net_addr,bin_mask):
    broadcast_ip = ""
 
    for bit in range(len(bin_mask)):
        if bin_mask[bit] == '1':
            broadcast_ip += net_addr[bit]
        else:
            broadcast_ip += '1'
    
    return broadcast_ip


def get_bin_net_address(bin_ip,bin_mask):
    net_ip = ""
        
    for bit in range(len(bin_mask)):
        if (bin_mask[bit] == '0' and bin_ip[bit] == '0') or (bin_mask[bit] == '1' and bin_ip[bit] == '0') or (bin_mask[bit] == '0' and bin_ip[bit] == '1'):
            net_ip+='0'
        else:
            net_ip+='1'
    
    return net_ip


def dec_bin(ip_oct):
    bin_oct =""
    while ip_oct > 0:
        resto = ip_oct % 2
        bin_oct+=str(resto)
        ip_oct //=2

    return bin_oct[::-1].zfill(8)


def bin_dec(bin_oct):
    bin_powers = [128,64,32,16,8,4,2,1]
    resultado= 0
    for i in range(len(bin_oct)):
        if bin_oct[i] == '1':
            resultado += bin_powers[i]
    
    return resultado


def separate_bin_octs(bin_mask):    
        get_8bits = ""
        separate_bin_octs = []

        for i in bin_mask:
            get_8bits += i
            if len(get_8bits) == 8: 
                separate_bin_octs.append(get_8bits)
                get_8bits = ""

        return separate_bin_octs


def get_bin_ip(ip):
    bin_ip = ""
    for oct in ip:
        bin_ip+= dec_bin(int(oct))

    return bin_ip


def get_bin_mask(mask):
    binary_mask =""
    for bit in range(32):
        mask-= 1
        if mask < 0:
            binary_mask+='0'
        else:
            binary_mask+='1'

    return binary_mask
    

def get_ip(ip):
    separator = ip.split('/')
    ip_octs = separator[0].split('.')

    return ip_octs


def get_mask(ip):
    separator = ip.split('/')
    mask = separator[1]

    return int(mask)


def is_valid_ip(ip):
    
    for oct in ip:
        if  int(oct) < 0 or int(oct) > 255:
            return False
    
    return True


def is_valid_mask(mask):
    return 1 <= mask <= 30

class IpAddress:
    def __init__(self,ip_and_mask):
        self.ip_and_mask = ip_and_mask
        self.ip = get_ip(self.ip_and_mask)
        self.mask = get_mask(self.ip_and_mask)

        if not is_valid_ip(self.ip) or not is_valid_mask(self.mask):
            raise ValueError ("Error: Non valid ip or mask")


    def ip_address(self):
        return f"{self.ip[0]}.{self.ip[1]}.{self.ip[2]}.{self.ip[3]}"


    def subnet_mask(self):

        bin_mask = get_bin_mask(self.mask)
        separated_bin_octs = separate_bin_octs(bin_mask)
        return f"{bin_dec(separated_bin_octs[0])}.{bin_dec(separated_bin_octs[1])}.{bin_dec(separated_bin_octs[2])}.{bin_dec(separated_bin_octs[3])}"


    def net_address(self):

        bin_mask = get_bin_mask(self.mask)
        bin_ip = get_bin_ip(self.ip)
        net_addr = get_bin_net_address(bin_ip,bin_mask)  
        separated_net_ip_bin_octs = separate_bin_octs(net_addr)

        return f"{bin_dec(separated_net_ip_bin_octs[0])}.{bin_dec(separated_net_ip_bin_octs[1])}.{bin_dec(separated_net_ip_bin_octs[2])}.{bin_dec(separated_net_ip_bin_octs[3])}"


    def broadcast(self):

        bin_mask = get_bin_mask(self.mask)
        bin_ip = get_bin_ip(self.ip)
        net_addr = get_bin_net_address(bin_ip,bin_mask)  
        broadcast_addr = get_bin_broadcast_address(net_addr,bin_mask)
        separated_broadcast_ip_bin_octs = separate_bin_octs(broadcast_addr)

        return f"{bin_dec(separated_broadcast_ip_bin_octs[0])}.{bin_dec(separated_broadcast_ip_bin_octs[1])}.{bin_dec(separated_broadcast_ip_bin_octs[2])}.{bin_dec(separated_broadcast_ip_bin_octs[3])}"
    

    def is_net_address(self):
        return self.ip_address() == self.net_address()
    

    def is_broadcast_address(self):
        return self.ip_address() == self.broadcast()
    

    def is_host_address(self):
        return not (self.is_broadcast_address() or self.is_net_address())
    

    def is_on_subnet(self,ip):
        return self.net_address() == ip


    def __eq__(self,other):
        return self.ip_address() == other.ip_address()
    

    def __str__(self):
        return self.ip_and_mask
            


if __name__ == '__main__':

    ip_and_mask = "192.168.2.2/24"
    ip_and_mask2 = "192.168.1.1/24"

    ip1 = IpAddress(ip_and_mask)
    ip2 = IpAddress(ip_and_mask2)

    print(ip1)

    print(ip1.ip_address())
    print(ip1.subnet_mask())
    print(ip1.net_address())
    print(ip1.broadcast())

    print(ip1.is_net_address())
    print(ip1.is_broadcast_address())
    print(ip1.is_host_address())

    print(ip1.is_on_subnet('192.168.2.0'))

    print(ip1 == ip2)

