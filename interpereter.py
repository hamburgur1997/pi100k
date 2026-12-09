pi = ""
file = open("pi.txt", "r")
segment = file.read(1000)
while segment != "":
    pi += segment
    segment = file.read(1000)
file.close()

while True:
    prog = input(">>> ")
    
    if prog.replace(" ", "") != pi[:len(prog.replace(" ", ""))]:
        raise Exception("Program is not pi.")

    prog = prog.replace(".", "").split(" ")
    codes = []
    running = []
    for section in prog:
        codes.append(len(section))
        running.append(len(section))
    
    memory = [0]
    selected = 0
    while running != []:
        if len(running) < 2 and running[0] != 3:
            raise Exception("Not enough arguments given.")
        if running[0] == 1:
            if running[1] + 1 > len(memory):
                memory += [0] * (running[1] + 1 - len(memory))
            selected = running[1]
            del running[1]
        elif running[0] == 2:
            memory[selected] = running[1]
            del running[1]
        elif running[0] == 3:
            if memory[selected] + 1 > len(memory):
                memory += [0] * (memory[selected] + 1 - len(memory))
            selected = memory[selected]
        elif running[0] == 4:
            if selected + 1 == len(memory):
                memory += [0]
            if running[1] == 0:
                memory[selected] += memory[selected+1]
            elif running[1] == 1:
                memory[selected] -= memory[selected+1]
            elif running[1] == 2:
                memory[selected] *= memory[selected+1]
            elif running[1] == 3:
                memory[selected] /= memory[selected+1]
            elif running[1] == 4:
                memory[selected] %= memory[selected+1]
            del running[1]
        elif running[0] == 5:
            if running[1] + 1 > len(memory):
                memory += [0] * (running[1] + 1 - len(memory))
            memory[running[1]] = memory[selected]
            del running[1]
        elif running[0] == 6:
            if running[1] == 0:
                print(memory[selected], end="")
            elif running[1] == 1:
                print(chr(memory[selected]), end="")
            del running[1]
        elif running[0] == 7:
            if running[1] == 0:
                memory[selected] = int(input())
            elif running[1] == 1:
                raw = input()
                for i in range(len(raw)):
                    if selected + i < len(memory):
                        memory[selected + i] = ord(raw[i])
                    else:
                        memory.append(ord(raw[i]))
            del running[1]
        elif running[0] == 8:
            if running[1] == 0:
                if memory[selected] != 0:
                    if running[2] != 3:
                        del running[3]
                    del running[2]
                del running[1]
            elif running[1] == 1:
                if memory[selected] == 0:
                    if running[2] != 3:
                        del running[3]
                    del running[2]
                del running[1]
            elif running[1] == 2:
                if memory[selected] > 0:
                    if running[2] != 3:
                        del running[3]
                    del running[2]
                del running[1]
            elif running[1] == 3:
                if memory[selected] < 0:
                    if running[2] != 3:
                        del running[3]
                    del running[2]
                del running[1]
        elif running[0] == 9:
            temp = running[1]
            del running[1:]
            running += codes[temp:]
        del running[0]
    print()