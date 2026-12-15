import pytest
from robot import Robot

@pytest.fixture
def bot():
    return Robot()

def test_travel_from_r(bot):
    bot = Robot()
    assert(bot.travel("r", "o")) == 1 #travelling from r to o should be distance 1
    assert(bot.travel("r","y")) == 2
    assert(bot.travel("r","g")) == 3
    assert(bot.travel("r","b")) == 4
    assert(bot.travel("r","v")) == 5

def test_travel_from_o(bot):
    assert(bot.travel("o","r")) == 5
    assert(bot.travel("o","y")) == 1
    assert(bot.travel("o","g")) == 2
    assert(bot.travel("o","b")) == 3
    assert(bot.travel("o","v")) == 4

def test_travel_from_y(bot):
    assert(bot.travel("y","r")) == 4
    assert(bot.travel("y","o")) == 5
    assert(bot.travel("y","g")) == 1
    assert(bot.travel("y","b")) == 2
    assert(bot.travel("y","v")) == 3
    

def test_travel_to_next_equivalent_location(bot):
    assert(bot.travel("r","r")) == 6
    assert(bot.travel("o","o")) == 6
    assert(bot.travel("y","y")) == 6
    assert(bot.travel("b","b")) == 6
    assert(bot.travel("g","g")) == 6
    assert(bot.travel("v","v")) == 6




