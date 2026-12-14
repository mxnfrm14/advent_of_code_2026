# red = r
# orange = o
# yellow = y
# green = g
# blue = b
# violet = v


pattern = "roygbv"
input = "bobbvyororrybbyyyyvvbrobrborrbrybvbbryryrobbryvboyvyrbrbvbyryvvrrbrrybbryryyobrrvrvrbrbyoybbrryoroyvvyyyvyyyyyybyrrrbyvroryyybyyybbybyovyvyyryrrobryvryryyyrryrooyoborvyvrvryrrrryrbrrrybryvrrryryborvrvyvryobryrroroyrryoobvyborybryyoybryoybyrororbyorrbroybbrvybryyyoryryoyrroyorvryoyvyroorrrrobrvvrobvbryyobrobbryyybrrvybrrryryybovorrbryorbrorobbrbbyoybvooyvrvrbyobrrybyyoybrrvryvobborvbrbbybvryrbbrryyyorvoyorbrbyybbyrrbyobybvvobbbrorrbvvrrybbyobvvyvoybyyryorboyybrroorrbrrrbbyvbyrrbobybryvorryoyrrvrryrrrrbbvvryyrrvybbbyybbrbyyvoyyobryybvoyyyrbyvorryyrybvbbyyovyyyoovrobrbyooryybybbrbyryrbbrybyyvyyrrbrbbbbbybyrbroyyyobyrrrbvrbrrvvbboyrbyyrvbovrrrvryyrryybryyorrvyborbbyoyoyyyrvrryyybbyrvvorybryyvbobrbyyrrybybvobbyyryoyyybbyooryrovrrvbvvrovoybyvybyryyyvyrbyyyrobrbbyrybybboyyyrryovoyybrrrroyoyoybryybryrryrrborrrvvrbobrybrvrvvyyrrvobyryyyryborryyvybobryybvrbvvyyorrryvyybrobyyyryrbbrybrbbyrryybryrrvbroryyorrryyyoyvbovoybyvbryvbyvybbrbyrborrbbvryvorrbybbrvorbbyrrovrroybyrob"

def total_distance(program: str) -> int:
    position = 0
    distance = 0

    for instruction in program:
        target = pattern.index(instruction)
        steps = (target - position) % len(pattern)
        if steps == 0:
            steps = len(pattern)

        distance += steps
        position = target

    return distance


def maximum_distance(program: str) -> int:
    remaining = [0] * len(pattern)
    for instruction in program:
        remaining[pattern.index(instruction)] += 1

    position = 0
    distance = 0

    for _ in program:
        for steps in range(len(pattern), 0, -1):
            target = (position + steps) % len(pattern)
            if remaining[target]:
                remaining[target] -= 1
                position = target
                distance += steps
                break

    return distance


if __name__ == "__main__":
    print(total_distance(input))
    print(maximum_distance(input))
