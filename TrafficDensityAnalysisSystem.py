import numpy as np

traffic_data = None

# 1. Enter traffic Data
def enter_data():
    global traffic_data
    data=[]
    print("Enter traffic for 7 days (24 hours each): ")
    print("Day      Hour1 Hour2 Hour3 Hour4 Hour5 Hour6 Hour7 Hour8 Hour9 Hour10 Hour11 Hour12 Hour13 Hour14 Hour15 Hour16 Hour17 Hour18 Hour19 Hour20 Hour21 Hour22 Hour23 Hour24")
    for i in range(7):
        while True:
            try:
                
                row = list(map(int, input(f"Day {i+1}: ").split()))
                if len(row) != 24:
                    print("Please enter exactly 24 values.")
                    continue
                data.append(row)
                break
            except:
                print("Please enter valid data.")
                
    traffic_data = np.array(data)
    print("Traffic Data recorded successfully.\n")
    
# 2. View Traffic Data
def display_traffic_data():
    if traffic_data is None:
        print("Node data available.\n")
        return
    print("\nTraffic Data (7 days x 24v hours): ")
    print(traffic_data, "\n")
# 3. Analyze Daily & Hourly Traffic
def analyze_data():
    if traffic_data is None:
        print("No data available.\n")
        return
    daily_total = np.sum(traffic_data, axis=1)
    hourly_avg = np.mean(traffic_data, axis=0)
    
    print("\nDaily Traffic Load: ")
    for i, val in enumerate(daily_total):
        print(f"Day {i+1}: {val}")
    print("\nAverage Hourly Traffic: ")
    print(hourly_avg.astype(int), "\n")

# 4. Identify Peak & Off-Peak Hours
def peak_hours():
    if traffic_data is None:
        print("No data available.\n")
        return
    hourly_total = np.sum(traffic_data, axis = 0)
    peak = np.argmax(hourly_total)
    off_peak = np.argmin(hourly_total)
    
    print(f"\nPeak Hour: Hour {peak} with traffic {hourly_total[peak]} ")
    print(f"Off-Peak Hour: Hour {off_peak} with traffic {hourly_total[off_peak]}")
    
# 5. Rank Days by Traffic Load
def rank_days():
    if traffic_data is None:
        print("No data available.\n")
        return
    daily_total = np.sum(traffic_data, axis = 1)
    ranks = np.argsort(-daily_total)
    print("\n Ranking of Days (Highest to Lowest Traffic): ")
    for i, idx in enumerate(ranks):
        print(f"Rank {i+1}: Day {idx + 1} ({daily_total[idx]})")
#-------------------------Main Program-------------------------
def main():
    while True:
        print("\n---------------Traffic Density Analysis System---------------")
        print("1. Enter Traffic Data")
        print("2. View Traffic Data")
        print("3. Analyze Traffic")
        print("4. Peak & Off-Peak Hours")
        print("5. Rank Days")
        print("6. Exit")
        choice = int(input("Enter the choice(1-6): "))
        
        if choice == 1:
            enter_data()
        elif choice == 2:
            display_traffic_data()
        elif choice == 3:
            analyze_data()
        elif choice == 4:
            peak_hours()
        elif choice == 5:
            rank_days()
        elif choice == 6:
            print("Exiting.....")
            break
        else:
            print("Invalid Choice. Try Again!.\n")
        
#--------------------------Main App-------------------------
if __name__ == '__main__':
    main()