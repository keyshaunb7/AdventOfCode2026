class Robot:
    def __init__(self,instructions):
        self.instructions = instructions
        self.path = "roybgv"
        for i in range(60):
            self.path += "roybgv"

    def travel(self,pos,dest):
        initial_pos = pos
        while (self.path[pos] != dest):
            pos++
        return pos - initial_pos

    def process_instructions(self):
        count = 0
        for i in range (len(self.instructions)):
            distance = travel(i,instructions[i])
            count += distance
            print(f"Robot travels distance {distance} to the next {instructions[i]} waypoint ")
        return count

