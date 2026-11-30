# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character("Eileen")
define c = Character("Chicken")

$ new = "yes"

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

    e "You've created a new Ren'Py game."

    e "Once you add a story, pictures, and music, you can release it to the world!"

    c "erm, how does this work?"

    show eileen concerned

    e "how did you get in here?"

    e "no but genuinly, what did you do to get here. this is a tutorial place"

    c "well i dunno, go get urself better code or smthing"

    $ new = "yes"

    if new == "yes":
        e "this is if statement testint message for true after 1 if"
    
    elif new == "no":
        e "this checks if var is false"


    # This ends the game.

    return




# Variables are made and changed using a dollar sign ($)
# Example: $ variable_name = "value"

