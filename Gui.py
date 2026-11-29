import tkinter as tk
from Lexer import cutTokenLine

root = tk.Tk() # main window
root.title("Lexer and Parser for TinyPie") # text in the title bar

# title banner on the top
title = tk.Label(root,text = "Lexer and Parser for TinyPie",font = ("Helvetica", 20),fg =  "white").grid(row=0, columnspan=4, padx=5, pady=5)

#Box where user can type source code
# Label above the input box
tk.Label(root,text="Source code input:",font = ("Helvetica", 10),).grid(row=1, column=0,padx=5, pady=5,sticky="ew")

#input text
input_box = tk.Text(root, height=20, width=60, bg="lightblue", fg="black")
input_box.grid(row=2, column=0, padx=5, pady=5,sticky="nsew")


# Results box
tk.Label(root,text="Result:",font = ("Helvetica", 10),).grid(row=1, column=1,padx=5,sticky="nsew", )

#Output text# Frame to hold output box and scrollbar
output_frame = tk.Frame(root)
output_frame.grid(row=2, column=1, padx=5, pady=5, sticky="nsew")

# Output text box
output_box = tk.Text(output_frame, height=20, width=60, bg="lightblue", fg="black")
output_box.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

# Vertical scrollbar
# scrollbar = tk.Scrollbar(output_frame, command=output_box.yview)
# scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

# Connect textbox to scrollbar
# output_box.config(yscrollcommand=scrollbar.set)

# parse tree label
tk.Label(root, text="Parse Tree:", font=("Helvetica", 10)).grid(row=1, column=3, padx=5, pady=5, sticky="nsew")

# parse tree box
parse_box = tk.Text(root, height=20, width=60, bg="lightblue", fg="black")
parse_box.grid(row=2, column=3, padx=5, pady=5, sticky="nsew")

# counter that contains the caption and number
counter_frame = tk.Frame(root)   #  container to keep caption and number side by side
counter_frame.grid(row=3, column=0, sticky="nsew",  padx=5, pady=5)  # under the input box and aligned left

# caption, placed first
# counter labels
tk.Label(counter_frame,text="Current Processing Line:").pack(side=tk.LEFT)
line_label = tk.Label(counter_frame,
                      text="0" ,
                      width=10,
                      relief=tk.SUNKEN)

line_label.pack(side=tk.LEFT, padx=5,) # placed right of the caption

#Makes expansion possible
root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)
root.grid_rowconfigure(2, weight=1)


current_line = 0 # what current line we are on

def currentLine():
    global current_line # allow changing
    current_line += 1 # add 1
    line_label.config(text=str(current_line)) # update counter line

# write line of parser output into the Parse Tree box
def out(text):
        parse_box.insert(tk.END, text + "\n")
        parse_box.see(tk.END)  # scroll down to the newest line
inToken = ("empty", "empty")


def accept_token():
    global inToken
    out("     accept token from the list:" + inToken[1])
    if Mytokens:
        inToken = Mytokens.pop(0)
    else:
        inToken = ("empty", "empty")


def multi():
    # multi -> int * multi | floatNum
    out("\n----parent node multi, finding children nodes:")
    global inToken
    if (inToken[0] == "float"):
        out("child node (internal): float")
        out("   float has child node (token):" + inToken[1])
        accept_token()
    elif (inToken[0] == "int"):
        out("child node (internal): int")
        out("   int has child node (token):" + inToken[1])
        accept_token()

        if (inToken[1] == "*"):
            out("child node (token):" + inToken[1])
            accept_token()

            out("child node (internal): multi")
            multi()
        else:
            out("error, you need * after the int in the multi")
    else:
        out("error, multi expects float or int")


def math():
    # math -> multi + multi
    out("\n----parent node math, finding children nodes:")
    global inToken

    out("child node (internal): multi")
    multi()

    if (inToken[1] == "+"):
        out("child node (token):" + inToken[1])
        accept_token()
    else:
        out("error, you need + after the first multi in the math")
        return

    out("child node (internal): multi")
    multi()


def exp():
    # Exp goes to key id = math
    out("\n----parent node exp, finding children nodes:")
    global inToken

    if (inToken[0] == "key"):
        out("child node (internal): key")
        out("   key has child node (token):" + inToken[1])
        accept_token()
    else:
        out("expect key word float as the first element of the expression!")
        return

    if (inToken[0] == "id"):
        out("child node (internal): identifier")
        out("   identifier has child node (token):" + inToken[1])
        accept_token()
    else:
        out("expect identifier as the second element of the expression!")
        return

    if (inToken[1] == "="):
        out("child node (token):" + inToken[1])
        accept_token()
    else:
        out("expect = as the third element of the expression!")
        return

    out("Child node (internal): math")
    math()


def comparison_exp():
    # compares two identifiers
    out("\n----parent node comparison_exp, finding children nodes:")
    global inToken

    # first name
    if (inToken[0] == "id"):
        out("child node (internal): identifier")
        out("   identifier has child node (token):" + inToken[1])
        accept_token()
    else:
        out("expect identifier!")
        return

    # greater than sign
    if (inToken[1] == ">"):
        out("child node (token):" + inToken[1])
        accept_token()
    else:
        out("expect >!")
        return

    # second name
    if (inToken[0] == "id"):
        out("child node (internal): identifier")
        out("   identifier has child node (token):" + inToken[1])
        accept_token()
    else:
        out("expect identifier after >!")


def if_exp():
    # handles the if line
    out("\n----parent node if_exp, finding children nodes:")
    global inToken

    # the if word
    if (inToken[1] == "if"):
        out("child node (token):" + inToken[1])
        accept_token()
    else:
        out("expect if!")
        return

    # open parenthesis
    if (inToken[1] == "("):
        out("child node (token):" + inToken[1])
        accept_token()
    else:
        out("expect (!")
        return

    # the comparison inside
    out("child node (internal): comparison_exp")
    comparison_exp()

    # close parenthesis
    if (inToken[1] == ")"):
        out("child node (token):" + inToken[1])
        accept_token()
    else:
        out("expect )!")
        return

    # colon at the end
    if (inToken[1] == ":"):
        out("child node (token):" + inToken[1])
        accept_token()
    else:
        out("expect :!")

# print_exp example: print ( "string" )
def print_exp():
    # handles the print line
    out("\n----parent node print_exp, finding children nodes:")
    global inToken

    # the print word
    if (inToken[1] == "print"):
        out("child node (token):" + inToken[1])
        accept_token()
    else:
        out("expect print!")
        return

    # open parenthesis
    if (inToken[1] == "("):
        out("child node (token):" + inToken[1])
        accept_token()
    else:
        out("expect (!")
        return

    # opening quote
    if (inToken[1] == '"'):
        out("child node (token):" + inToken[1])
        accept_token()
    else:
        out("expect quote!")
        return

    # the text inside the quotes
    if (inToken[0] == "string"):
        out("child node (internal): string")
        out("   string has child node (token):" + inToken[1])
        accept_token()
    else:
        out("expect string!")
        return

    # closing quote
    if (inToken[1] == '"'):
        out("child node (token):" + inToken[1])
        accept_token()
    else:
        out("expect quote!")
        return

    # close parenthesis
    if (inToken[1] == ")"):
        out("child node (token):" + inToken[1])
        accept_token()
    else:
        out("expect )!")

def parser(tokenList):
    global inToken, Mytokens
    Mytokens = list(tokenList)
    out("Parsing: " + " ".join(t[1] for t in tokenList))
    inToken = Mytokens.pop(0)

    # pick which function to use
    if (inToken[1] == "if"):
        if_exp()
    elif (inToken[1] == "print"):
        print_exp()
    else:
        exp()

    # ended on a semicolon or used every token
    if (inToken[1] == ";" or inToken[0] == "empty"):
        out("\nparse tree building success!")
    else:
        out("\nparse tree building failed!")

def nextButton():
    global current_line

    lines = input_box.get("1.0", tk.END).splitlines()

    while current_line < len(lines) and not lines[current_line].strip():
        currentLine()

    if current_line < len(lines):
        line = lines[current_line]
        tokens = cutTokenLine(line)
        out(" - Parse tree for line " + str(current_line + 1) + " - ")
        parser(tokens) # build the parse tree

        output_box.insert(tk.END, "Source: " + line + "\n")
        for t in tokens: # show each token and <type, token>
            output_box.insert(tk.END, "<" + t[0] + "," + t[1] + ">\n")
        output_box.insert(tk.END, "\n") # blank line between lines


        currentLine()
        output_box.see(tk.END)

# calls nextButton when clicked and the label
# next line button
next_button = tk.Button(root, text="Next Line", command=nextButton)
next_button.grid(row=4, column=0, padx=5, pady=10)


# quit button
# command to close window
quit_button = tk.Button(root,
                        text="Quit",
                        command=root.destroy)
quit_button.grid(row=4, column=1, padx=5, pady=10)


root.mainloop()   # keep the window open and wait for user to input or close