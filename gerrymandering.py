"""
Name: Muhammad Usman
Date: Oct 21 2026
CSC 201
Project 2-Gerrymandering

This programs analyzes the voting in the state entered by the user for a particular election
whose data is stored in a file. The program displays that voting data from that state by district
in a stacked bar chart, displays the statistics by district used to determine gerrymandering,
and computes whether there was gerrymandering in this election in favor of the Democrats or Republicans.


"""

from graphics2 import *

FILE_NAME = 'districts.txt'
MIN_NUM_DISTRICTS = 3
EFFICIENCY_GAP_LIMIT = 8

WINDOW_WIDTH = 500
WINDOW_HEIGHT = 750
DEFAULT_BAR_HEIGHT = 20
SPACE_BETWEEN = 5


def drawBars(state, districtVotes):
    numDistricts = len(districtVotes)

    window = GraphWin("District Overview for " + state.title(), WINDOW_WIDTH, WINDOW_HEIGHT)

    neededHeight = numDistricts * DEFAULT_BAR_HEIGHT + (numDistricts + 1) * SPACE_BETWEEN
    if neededHeight <= WINDOW_HEIGHT:
        barHeight = DEFAULT_BAR_HEIGHT
    else:
        barHeight = (WINDOW_HEIGHT - (numDistricts + 1) * SPACE_BETWEEN) / numDistricts

    
    barWidth = WINDOW_WIDTH - 40

    for i in range(numDistricts):
        democraticVotes, republicanVotes = districtVotes[i]
        totalVotes = democraticVotes + republicanVotes

        top = SPACE_BETWEEN + i * (barHeight + SPACE_BETWEEN)
        bottom = top + barHeight

        if totalVotes > 0:
            blueWidth = democraticVotes / totalVotes * barWidth
            redWidth = barWidth - blueWidth

            # Drawing the blue Democratic section
            if blueWidth > 0:
                blueBar = Rectangle(Point(20, top),Point(20 + blueWidth, bottom))
                blueBar.setFill('blue')
                blueBar.draw(window)

            # Drawing the red Republican section
            if redWidth > 0:
                redBar = Rectangle(Point(20 + blueWidth, top),Point(20 + barWidth, bottom))
                redBar.setFill('red')
                redBar.draw(window)

    # middle line of the window
    middle = Line(Point(WINDOW_WIDTH / 2, 0),Point(WINDOW_WIDTH / 2, WINDOW_HEIGHT))
    middle.draw(window)

    window.getMouse()
    window.close()


def main():
    state = input("Which state do you want to look up? ")
    print()

    file = open(FILE_NAME, "r")
    stateData = None

    # reading the file line by line
    for line in file:
        data = line.strip().split(",")

        if data[0].lower() == state.lower():
            stateData = data
            break

    file.close()

    if stateData is None:
        print("State not found.")
        return

    numDistricts = (len(stateData) - 1) // 3

    democraticSurplus = 0
    republicanSurplus = 0
    totalAllVotes = 0
    districtVotes = []

    print("District   Democratic Votes   Republican Votes   Surplus Democrat   Surplus Republican")

    # Calculatig the surplus votes for each district
    for i in range(numDistricts):
        district = stateData[1 + i * 3]
        democraticVotes = int(stateData[2 + i * 3])
        republicanVotes = int(stateData[3 + i * 3])

        totalVotes = democraticVotes + republicanVotes
        votesNeeded = totalVotes // 2 + 1

        if democraticVotes > republicanVotes:
            demSurplus = democraticVotes - votesNeeded
            repSurplus = republicanVotes
        else:
            demSurplus = democraticVotes
            repSurplus = republicanVotes - votesNeeded

        if repSurplus < 0:
            repSurplus = 0

        democraticSurplus += demSurplus
        republicanSurplus += repSurplus
        totalAllVotes += totalVotes
        districtVotes.append((democraticVotes, republicanVotes))

        print(f"{district:>4}   {democraticVotes:>16,}   {republicanVotes:>16,}   {demSurplus:>16,}   {repSurplus:>16,}")

    # Print the total surplus votes
    print()
    print(f"Total surplus Democratic votes: {democraticSurplus:,}")
    print(f"Total surplus Republican votes: {republicanSurplus:,}")

    stateName = state.title()

    # Calculating the efficiency gap
    if numDistricts < MIN_NUM_DISTRICTS:
        print("Gerrymandering computation only valid when more than 2 districts.")
    elif totalAllVotes == 0:
        print("Cannot calculate the efficiency gap because there are no votes.")
    else:
        if democraticSurplus > republicanSurplus:
            efficiencyGap = (democraticSurplus - republicanSurplus) / totalAllVotes
            beneficiary = "Republicans"
        else:
            efficiencyGap = (republicanSurplus - democraticSurplus) / totalAllVotes
            beneficiary = "Democrats"

        gapPercent = efficiencyGap * 100

        if gapPercent >= EFFICIENCY_GAP_LIMIT:
            seats = gapPercent / (100 / numDistricts)
            print(f"Gerrymandering in {stateName} favoring {beneficiary} worth {seats:.2f} congressional seats.")
        else:
            print(f"No evidence of gerrymandering in {stateName}.")

    
    drawBars(state, districtVotes)


main()
