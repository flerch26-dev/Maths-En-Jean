
dictionary = {"L", #long branch
              "S", #short branch 
              "+", #turn left
              "[", #save position
              "]" #return to position
              }

#rules for mutant deer
axiomMutant = "S"
rulesMutant = {"S" : "L", "L" : "L[+S]S"}
#Since a small becomes a large, it doubles in length over an iteration
#And since a large becomes a large and two smalls, it aso doubles over an iteration
#So on average, it quadruples over 2 iterations, or it doubles every time, because 4/2 = 2

#rules for regular deer
axiomNormal = "L"
rulesNormal = {"L" : "L[+L]L"}
#The length triples every iteration ; however, since we are using big branches, we multiply the length by two every time

def ApplyLSystemMutant(numIterations):
    string = axiomMutant
    for i in range(numIterations):
        new_string = ""
        for char in string:
            if char in rulesMutant:
                new_string += rulesMutant[char]
            else:
                new_string += char
        string = new_string
    return string

def ApplyLSystemNormal(numIterations):
    string = axiomNormal
    for i in range(numIterations):
        new_string = ""
        for char in string:
            if char in rulesNormal:
                new_string += rulesNormal[char]
            else:
                new_string += char
        string = new_string
    return string

def DrawLSystem(t, scrollx, scrolly, string, screen, bigBranch, smallBranch):
    t.Penup()
    t.GoTo(300 - scrollx, 400 - scrolly)
    t.dir = 0
    t.Pendown()
    stack = []

    for char in string:
        if char == "S":
            t.forward(smallBranch, screen)
        elif char == "L":
            t.forward(bigBranch, screen)
        elif char == "+":
            t.left(45)
        elif char == "[":
            stack.append((t.turtle_pos, t.dir))
        elif char == "]":
            position, heading = stack.pop()
            t.Penup()
            t.GoTo(position[0], position[1])
            t.dir = heading
            t.Pendown()