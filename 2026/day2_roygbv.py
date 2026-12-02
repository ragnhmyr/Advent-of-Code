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

#part 2
def rearrange_program_and_run_new_program(program):
    want_order = ["r", "v","b","g","y","o"]
    dict = {}
    new_program = ""
    for char in want_order:
        amount = program.count(char)
        new_program += char * amount
    print("new_program: ", new_program)
    return robot_travel(new_program)

#test cases
print (robot_travel("obbvb"))
print (robot_travel("roygbv"))
print (robot_travel("vbgyor"))
print (robot_travel("vvvvvv"))

#propercase
day2_input = ("roggyrgyoyvyyrvyrgovrrvrgorgvrrygroyyorvgryggvrygoryoyygovrorvrvgrorgygyrvryoroorryryrgrrorvrrgrgrrvrrvgvggryoyoyvyrvrrroyrrgvorvyrrvgyggroggrrrrgyrgvgvvgvrrvrgryoogrvrrryvvgyrryorrvygrrrrrrryrorrgvoyoyyygvrrrgoyyrrrgygvoogyrvrrrygrgrooovogrryrggrvvrygygvrgrggggryrrrorygvyyrrgrrrgvyyoryvorvrgryrrrryyvrorrggryyyvrrrgovyvoogvgyorroyrvyyyvgyygorryoygrogrrrvgrvgvygovyygrvrrrrvgyyvgooryrrrryyroyorrrooogyyrrgogyvgygvoogrrvoygvvyrgvoororrvgroooovgoogrroggvvroryyyoyoyvyvvyrrvyggvoygyygoygvryyyvgyvrrgyggrryovryvyrrrrrorvrgrggvgyygogyrovrvogrvorgryrrvvgvgrvygrgyrrrvroyvovoggrgvrvrrgryrryrrggggrgvrgvyyogoygrrrygoryrvyrrryorrrrovgvrrryrorvgyygrvvggyvvygyvyyyggrvryyoorrrgvryrrvgrgvgyoryoryrogvrvyorgoggryoryrryyvrggrygvygooryggogyyggygggrrrrrvyrrgrgorgyvoryrrgrorooogrgvyrgyorvvgyoogrorrryrovogoovoogyggrgvgyygvrrvgrooygrggoovvyvrrgorrgorgryrygrrgvryrvrvrrvvrgvyrrorrorvgroorgryrrrrgvgygrrgoyggooryyrgggyoorovrygrrovgrygyoyo")
print (robot_travel(day2_input))

#test cases part 2
print("******PART 2******")
assert rearrange_program_and_run_new_program("rybryb") == 32
assert rearrange_program_and_run_new_program("rvvvbg") == 33
assert rearrange_program_and_run_new_program("groovyyoyo") == 55
assert rearrange_program_and_run_new_program("roygbvroygbvroygbv") == 103

#propercase part 2
print(rearrange_program_and_run_new_program(day2_input))