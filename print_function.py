if __name__ == '__main__':
    n = int(input())
    
    def run(n):
        x = 1
        if 1 <= n and n <= 150:
            while x <= n:
                print(x, end ='')
                x += 1
    run(n)
