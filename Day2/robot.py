class Robot:
    def __init__(self):
        self.locations = {
                "r" : 0,
                "o" : 1,
                "y" : 2,
                "g" : 3,
                "b" : 4,
                "v" : 5 }


    def travel(self,pos,dest):
        locations = self.locations
        initial_pos = pos
        if locations[pos] == locations[dest]:
            return len(locations)
        if locations[pos] > locations [dest]:
            print(list(locations.keys())[-1])
            return (locations[list(locations.keys())[-1]]- locations[pos]) + (locations[dest]+1)
        return locations[dest] - locations[pos]
    def process_instructions(self, instructions):
        i = count = distance= 0
        position = "r"
        while i <(len(instructions)):
            distance = self.travel(position,instructions[i])
            count += distance
            print(f"Robot travels distance {distance} from {position} to the next {instructions[i]} waypoint. Current count: {count} ")
            position = instructions[i]
            i += 1
        return count 



# I dont know why I made the robot a class but I did it so I am doing it 

