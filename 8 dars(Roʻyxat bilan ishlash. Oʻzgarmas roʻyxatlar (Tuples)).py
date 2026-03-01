#O'zingizga ma'lum davlatlarning ro'yxatini tuzing va ro'yxatni konsolga chiqaring
#davlatlar = ["O'zbekiston","Qozog'iston", "Rossiya", "Malayziya", "Singapur", "AQSh"]
#print(davlatlar)


#Ro'yxatning uzunligini konsolga chiqaring
#print(len(davlatlar))

#sorted() funktsiyasi yordamida ro'yxatni tartiblangan holda konsolga chiqaring
#print(sorted(davlatlar))

#sorted() yordamida ro'yxatni teskari tartibda konsolga chiqaring
#print(sorted(davlatlar, reverse = True))

#Asl ro'yxatni qaytadan konsolga chiqaring
#print(davlatlar)

#reverse() metodi yordamida ro'yxatni ortidan boshlab chiqaring
#davlatlar.reverse()
#print(davlatlar)

#sort() metodi yordamida ro'yxatni avval alifbo bo'yicha, keyin esa alifboga teskari tartibda konsolga chiqaring.
#davlatlar.sort()
#print(davlatlar)
#davlatlar.sort(reverse = True)
#print(davlatlar)

#120 dan 1200 gacha bo'lgan juft sonlar ro'yxatini tuzing.
#j_sonlar = list(range(120, 1200, 2))

#Ro'yxatdagi sonlar yig'indisini hisoblang va konsolga chiqaring
#print(sum(j_sonlar))

#Ro'yxatdagi eng katta va eng kichik son o'rtasidagi ayirmani hisoblang va konsolga chiqaring
#print(max(j_sonlar) - min(j_sonlar))

#Ro'yxatdagi elementlar sonini hisoblang
#print(len(j_sonlar))

#Ro'yxatning boshidan, o'rtasidan va oxiridan 20 ta qiymatni konsolga chiqaring
#print(j_sonlar[:20])
#print(j_sonlar[260:280])
#print(j_sonlar[-20:])

#taomlar degan ro'yxat yarating va ichiga istalgan 5ta taomni kiriting
#taomlar = ['manti', 'palaw', 'shashlik', 'pelmen', 'quwirdaq']

#nonushta degan yangi ro'yxatga taomlardan nusxa oling
#nonushta = taomlar[:]
#print(nonushta)
#Yangi ro'yxatda faqat nonushtaga yeyiladigan taomlarni qoldiring, va qo'shimcha 2 ta taom qo'shing
#nonushta.remove('manti')
#nonushta.remove('palaw')
#nonushta.remove('shashlik')
#nonushta.append('mayek')
#nonushta.append('sasiska')

#Ikkala ro'yxatni ham (taomlar va nonushta) konsolga chiqaring
#print(taomlar)
#print(nonushta)

#Yuqoridagi nonushta ro'yxatini o'zgarmas ro'yxatga aylantiring va nonushta[0] = "qaymoq va non" deb qiymat berib ko'ring.
#nonushta = tuple(nonushta)
#print(nonushta)
#nonushta[0] = "qaymoq va non"



