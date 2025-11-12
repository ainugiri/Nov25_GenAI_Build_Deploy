def traffic_signal_action(signal_color):        
    if signal_color == "red":
        print("Stop")
    elif signal_color == "yellow":
        print("Caution")
    elif signal_color == "green":
        print("Good to go")
    else:
        print("Invalid color")

color = input("Enter the traffic signal color: ").lower()
traffic_signal_action(color)