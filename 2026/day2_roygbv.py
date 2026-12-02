starting_letter = ["r", "o", "y", "g", "b", "v"]

def robot_travel_letter(this_letter,next_letter):
    print("this_letter: ", this_letter, "next_letter: ", next_letter)
    dist = 0
    if this_letter == next_letter:
        dist = 6
    else:
        this_index = starting_letter.index(this_letter)
        next_index = starting_letter.index(next_letter)
        if this_index > next_index:
            dist = 6 - abs(this_index - next_index)
        else:
            dist = abs(this_index - next_index)
    print("this dist: ", dist)
    return dist

def robot_travel(program):
    print("program: ", program)
    dist = 0
    start_letter = "r"
    for i in range(len(program)):
        dist += robot_travel_letter(start_letter, program[i])
        start_letter = program[i]
        print("dist sum: ", dist)
    return dist

#test cases
print (robot_travel("obbvb"))
print (robot_travel("roygbv"))
print (robot_travel("vbgyor"))
print (robot_travel("vvvvvv"))

#propercase
print (robot_travel("roggyrgyoyvyyrvyrgovrrvrgorgvrrygroyyorvgryggvrygoryoyygovrorvrvgrorgygyrvryoroorryryrgrrorvrrgrgrrvrrvgvggryoyoyvyrvrrroyrrgvorvyrrvgyggroggrrrrgyrgvgvvgvrrvrgryoogrvrrryvvgyrryorrvygrrrrrrryrorrgvoyoyyygvrrrgoyyrrrgygvoogyrvrrrygrgrooovogrryrggrvvrygygvrgrggggryrrrorygvyyrrgrrrgvyyoryvorvrgryrrrryyvrorrggryyyvrrrgovyvoogvgyorroyrvyyyvgyygorryoygrogrrrvgrvgvygovyygrvrrrrvgyyvgooryrrrryyroyorrrooogyyrrgogyvgygvoogrrvoygvvyrgvoororrvgroooovgoogrroggvvroryyyoyoyvyvvyrrvyggvoygyygoygvryyyvgyvrrgyggrryovryvyrrrrrorvrgrggvgyygogyrovrvogrvorgryrrvvgvgrvygrgyrrrvroyvovoggrgvrvrrgryrryrrggggrgvrgvyyogoygrrrygoryrvyrrryorrrrovgvrrryrorvgyygrvvggyvvygyvyyyggrvryyoorrrgvryrrvgrgvgyoryoryrogvrvyorgoggryoryrryyvrggrygvygooryggogyyggygggrrrrrvyrrgrgorgyvoryrrgrorooogrgvyrgyorvvgyoogrorrryrovogoovoogyggrgvgyygvrrvgrooygrggoovvyvrrgorrgorgryrygrrgvryrvrvrrvvrgvyrrorrorvgroorgryrrrrgvgygrrgoyggooryyrgggyoorovrygrrovgrygyoyo"))