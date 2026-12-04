# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character("Eric", color="#c8ffc8")
define m = Character("Madaline", color="#c8c8ff")



# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg room

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show eileen happy

    # These display lines of dialogue.

    "1 ___ till ___"

    m "uugghhhhhhh. what time is it?"

    "I couldnt imagine doing this every day for the next 4 years."

    m "I believe tha there are plenty more capable people than me. I would have loved just to stay home"

    show eileen concerned

    m "geez. Well i guess i should get going."

    scene bg stuff

    show eileen happy

    m "wait when did this place uhh"

    m ". . ."

    m "i mean sure ig. this place doesnt look much like a ship"
    
    # how to make a choice in renpy yo please help.
    # also why does vs code like, do all this stuff yo. 

    # This ends the game.

    return


