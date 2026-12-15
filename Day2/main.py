from robot import Robot

instructions = ""
with open("instructions.txt", "r") as f:
    for line in f:
        for ch in line:
            if ch.isalpha():                
                instructions += ch

bot = Robot()

print(f"The robot travelled a total of {bot.process_instructions(instructions)}")
