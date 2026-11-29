import re


def cutTokenLine(line):
    output = [] # empty list to hold tokens
    original = line # save line before cutting
    while line: # keep going until line end
        spaces = re.match(r"\s+", line) # look for spaces


        if spaces:
            line = line[spaces.end():]
            continue

        string_match = re.match(r'"(.*?)"', line) # look for strings
        if string_match:
            text = string_match.group()[1:-1]
            output.append(("sep",'"'))
            output.append(("string", text))
            output.append(("sep",'"'))
            line = line[string_match.end():] # cut  from line
            continue

        operator = re.match(r"(\+|\>|\=|\*)", line) # look for operators
        if operator:
            output.append(("op", operator.group()))
            line = line[operator.end():] # cut  from line
            continue

        separators =  re.match(r"[(:;\")]", line)
        if separators:
            output.append(("sep", separators.group()))
            line = line[separators.end():]
            continue

        float_match = re.match(r"(\d+\.\d+)", line) # look for float
        if float_match:
            output.append(("float", float_match.group()))
            line = line[float_match.end():]
            continue

        keyword_match = re.match(r"(if|else|int|float)\b", line) # look for keyword
        if keyword_match:
            output.append(("key", keyword_match.group()))
            line = line[keyword_match.end():]  # cut  from line
            continue

        identifier = re.match(r"[A-Za-z]+\d*", line)
        if identifier:
            output.append(("id", identifier.group()))
            line = line[identifier.end():]
            continue


        num_match = re.match(r"\d+", line) # look for number at the start
        if num_match: # found number
            output.append(("int", num_match.group())) # label and add number to list
            line = line[num_match.end():]  # cut number from line

        else: # print error
            print("No token found")
            break

    return output