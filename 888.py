while 1:
    print("歡迎來算BMI!請輸入身高和體重")
    weight = input ("輸入你的體重(公斤):")
    weight = float (weight)
    height = input("輸入你的身高(公尺):")
    height = float(height)
    BMI = float(weight / (height*height))
    print(BMI)
    if BMI < 18.5:
        print("體重過輕")
    elif BMI >= 18.5 and BMI < 24:
        print("體重正常")
    else :print("體重過重")