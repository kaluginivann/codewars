# Mission
# A space laboratory has 32 tanks, numbered 0 to 31. Decode their sensor packets and return the IDs whose gates must close.

# Read the packet
# Each packet is an eight-character string, MTEiiiii. A bit is a 0 or 1. Read the first three bits from left to right:

# Part	Meaning of 1	Meaning of 0
# M	Motion detected: the tank is occupied	No motion: the tank is unoccupied
# T	High toxicity	Low toxicity
# E	High electrical charge	Low electrical charge
# The final five bits, iiiii, encode the tank ID in binary (base 2). Their weights are 16, 8, 4, 2, 1: 00111 means 4 + 2 + 1 = 7.

# The gate policy
# Close the gate when at least one condition holds:

# Toxicity and electrical charge are both low.
# The tank is unoccupied and toxicity is high.
# Electrical charge is high, regardless of the other readings.
# Otherwise, leave the gate open. The ID does not affect this decision. Each packet produces at most one output ID, even if several conditions hold.

# A little propositional logic
# A proposition is a true-or-false statement; these two truth values are called Boolean values. Here, M, T, and E name the sensor propositions: 1 means true, 0 means false.

# Logical connectives combine propositions. P and Q below stand for any propositions:

# Notation	Read as	Meaning
# ¬P	NOT P	True when P is false
# P ∧ Q	P AND Q	True when both are true
# P ∨ Q	P OR Q	True when at least one is true, including both
# P ⇔ Q	P if and only if Q	True when P and Q have the same truth value
# Parentheses group expressions. With Close meaning "the gate must close", the policy is:

# Close ⇔ (¬T ∧ ¬E) ∨ (¬M ∧ T) ∨ E

# A model assigns truth values to the propositions; each sensor reading supplies one model. Evaluating a logical sentence in a model is model checking; here it decides the gate's state. A truth table lists all 2³ = 8 sensor combinations.

# Propositional logic is used to represent and evaluate rules in artificial intelligence and control systems.

# In Python, NOT/AND/OR use not/and/or; Boolean == corresponds to ⇔.

# Implement get_closed_tank_ids(packets): accept a list of packet strings and return a list of integers.

# Your task
# Return the tank ID for each packet whose gate must close, preserving input order and duplicate IDs. Process packets independently: a later packet with the same ID does not replace an earlier reading.

# Inputs contain 0–10,000 valid eight-bit strings and no null values. An empty input returns an empty result. Do not modify the input; input validation is not required.

# Examples
# 01000111 has sensors M = 0, T = 1, E = 0 and ID 00111 = 7. Condition 2 holds: return [7].

# For 11000111, none of the closing conditions holds: return [].

# get_closed_tank_ids(["01000111"])  # [7]
# get_closed_tank_ids(["11000111"])  # []
# get_closed_tank_ids([
#     "00011111", "11000111", "01000000", "11100111", "00111111"
# ])  # [31, 0, 7, 31]
# get_closed_tank_ids([])  # []


def get_closed_tank_ids(packets):
    result = []
    for packet in packets:
        m = packet[0] == '1'
        t = packet[1] == '1'
        e = packet[2] == '1'
        tank_id = int(packet[3:8], 2)
        
        close = ((not t and not e) or (not m and t) or e)
        if close:
            result.append(tank_id)
    return result