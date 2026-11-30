def 엄마():
    지우 = 10000
    성민 = 10000

    def 아이(사용금액):
        nonlocal 지우, 성민
        price = 사용금액
        if price <= 지우:
            지우 -= price
            print("사용 금액:", price)  
        
        else:
            print("사용 금액:", price, "잔액 부족")
            
        
        print("남은 용돈:", 지우)
    return 아이

지우 = 엄마()

지우(1000)  
지우(2000)
지우(3000)