def weather_condition(weather):
    if weather == "sunny":
        print ("It's a bright and beautiful day!")
    elif weather == "rainy":
        print ("Don't forget your umbrella, it is raining!")
    elif weather == "cloudy":
        print ("A perfect day for a walk in the park.")
    elif weather == "snowy":
        print ("Time to build a snowman!")
    else:
        print ("Unrecognize weather condition.")
weather_condition("sunny")