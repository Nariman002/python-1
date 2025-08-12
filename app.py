
# 1.İki ədədin böyük olanını tap.

a = 123456789
b = 987654321

if a > b:
    print("Böyük olan:", a)
    
elif b > a:
    print("Böyük olan:", b)
    
else:
    print("Ədədlər bərabərdir")
    
    
    
    
    
# 2.İstifadəçidən üç ədəd al və onların ortalamasını tap.

a = 9000
b = 30000
c = 60000

ortalamasi = (a + b + c) / 3
 
print("Üç ədədin ortalaması:", ortalamasi)





# 3. ⁠İstifadəçidən bir ədəd al, əgər 0-dan kiçikdirsə → “Mənfi”, əgər bərabərdirsə 0 → “Sıfır”, əks halda → “Müsbət” yazdır

a = 3

if a < 0:
    print("Mənfi")
    
elif a == 0:
    print("Sıfır")
    
else:
    print("Müsbət")
    
    
    
    
    #4. ⁠İstifadəçidən ay nömrəsi al (1-12):
ay = 5
if ay ==  1 or ay == 2 or ay == 12:
    
    print("Bu ay qışdır")
    
elif ay == 3 or ay == 4 or ay == 5:
    print("Bu ay yazdır")
    
elif ay == 6 or ay == 7 or ay == 8:
    print("Bu ay yaydır")
    
else:
    print("Bu ay payızdır")
    
    
    
    
#5. 	Əgər 18 və yuxarıdırsa → soruş “Sürücülük vəsiqən varmı?”

yaş = 20
if yaş >= 18:
    print("Sürücülük vəsiqən varmı?")
    
    vətəndaş = "bəli"  
    
    if vətəndaş == "bəli":
        print("maşın sürə bilərsən")
        
    else:
        print("maşın sürə bilməzsən")
        
else:
    print("Sürücülük vəsiqən yoxdur")
    
    
