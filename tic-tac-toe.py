def checkwin(xstate,zstate) :
    wins = [[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]]
    for win in wins:
        if(xstate[win[0]] + xstate[win[1]] + xstate[win[2]] == 3) : 
            printboard(xstate,zstate)
            print("X won the match")
            return 1
        if(zstate[win[0]] + zstate[win[1]] + zstate[win[2]] == 3) : 
            printboard(xstate,zstate)
            print("O won the match")
            return 0

    return -1

def printboard(xstate,zstate) : 
    a = 'X' if xstate[0]  else 'O' if zstate[0]  else 0
    b = 'X' if xstate[1]  else 'O' if zstate[1]  else 1
    c = 'X' if xstate[2]  else 'O' if zstate[2]  else 2
    d = 'X' if xstate[3]  else 'O' if zstate[3]  else 3
    e = 'X' if xstate[4]  else 'O' if zstate[4]  else 4
    f = 'X' if xstate[5]  else 'O' if zstate[5]  else 5
    g = 'X' if xstate[6]  else 'O' if zstate[6]  else 6
    h = 'X' if xstate[7]  else 'O' if zstate[7]  else 7
    i = 'X' if xstate[8]  else 'O' if zstate[8]  else 8
    print(f"{a}| {b} | {c}")
    print(f"--|---|--")
    print(f"{d}| {e} | {f}")
    print(f"--|---|--")
    print(f"{g}| {h} | {i}")

if __name__ == "__main__":

    turn = 1
    count = 0
    xstate = [0,0,0,0,0,0,0,0,0]
    zstate = [0,0,0,0,0,0,0,0,0]
    while True:
        count = count + 1
        printboard(xstate,zstate)
        if(turn == 1) : 
            print("X's chance")
            value = int(input("Enter the value:"))
            xstate[value] = 1
            cwin = checkwin(xstate,zstate)
            
        else:
            print("O's chance")
            value = int(input("Enter the value:"))
            zstate[value] = 1
            cwin = checkwin(xstate,zstate)
        if (cwin != -1) :
            print("Match Over") 
            break 
        if(count == 9) : 
            printboard(xstate,zstate)
            print("Match  Draw")
            break  

        turn = 1 - turn