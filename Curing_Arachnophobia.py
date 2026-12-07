# There is no single treatment that works for every phobia, but some people cure it by being gradually exposed to the phobic situation or object. In this kata we will try curing arachnophobia by drawing primitive spiders.

# Our spiders will have legs, body, eyes and a mouth. Here are some examples:

# /\((OOwOO))/\

# /╲(((0000w0000)))╱\

# ^(oWo)^
# You will be given four values:

# leg size where each value stands for its own leg type: 1 for "^ ^", 2 for "/\ /\", 3 for "/╲ ╱\", 4 for "╱╲ ╱╲"
# body size where each value stands for its own body type: 1 for "( )", 2 for "(( ))", 3 for "((( )))"
# mouth representing the spider's mouth
# eye representing the spider's eye
# Note: the eyes are symmetric, and their total amount is 2 to the power of body size.

# You will also be given only valid data. That's it for the instructions, you can start coding!

def draw_spider(leg_size, body_size, mouth, eye):
    legs = {
        1: ("^", "^"),
        2: ("/\\", "/\\"),
        3: ("/╲", "╱\\"),
        4: ("╱╲", "╱╲")
    }
    
    left_leg, right_leg = legs[leg_size]
    
    left_body = "(" * body_size
    right_body = ")" * body_size
    
    eyes_per_side = (2 ** body_size) // 2
    left_eyes = eye * eyes_per_side
    right_eyes = eye * eyes_per_side
    
    return left_leg + left_body + left_eyes + mouth + right_eyes + right_body + right_leg