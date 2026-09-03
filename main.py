import math

def string_check(question, valid_ans_list, num_letters):
    """Checks that users enter the full word
    or the first letter of a word from a list of valid responses"""

    while True:

        response = input(question).lower()

        for item in valid_ans_list:

            # check if the response is the entire word
            if response == item:
                return item

            # check if it's the first letter
            elif response == item[:num_letters]:
                return item

        print(f"Please choose an option from {valid_ans_list}")


def num_check(question, num_type, exit_code=None):
    """Checks users enter an integer / float that is more than
    zero (or the optional exit code)"""

    if num_type == "integer":
        error = "Please enter an integer more than zero."
        change_to = int
    else:
        error = "Please enter a number more than zero."
        change_to = float

    while True:
        response = input(question).lower()

        # check for the exit code
        if response == exit_code:
            return response

        try:
            # Change the response to an integer and check that it's more than zero
            response = change_to(response)

            if response > 0:
                return response
            else:
                print(error)

        except ValueError:
            print(error)

def num_den():

    side_list.remove(u_side)
    n_type = side_list[0]
    d_type = side_list[1]

    numerator = num_check(f'What is the {side_list[0]}? ', float)
    denominator = num_check(f'What is the {side_list[1]}? ', float)
    return numerator, denominator, n_type, d_type


side_list = ['opposite', 'adjacent', 'hypotenuse']
opp = 0
adj = 0
hyp = 0
theta = 0
answer = 0

mode = string_check('This is a right-angle triangle solver. Pythagoras or Trigonometry? ',
                             ['pythagoras', 'trigonometry'], 1)

# run code
if mode == 'pythagoras':
    hypotenuse = string_check('Solve for hypotenuse? ', ['yes', 'no'], 1)

    if hypotenuse == 'yes':

        side_a = num_check('Side A: ', float)
        side_b = num_check('Side B: ', float)
        answer = (math.sqrt(side_a ** 2 + side_b ** 2))
    else:
        while True:
            hyp = num_check('Hypotenuse: ', float)
            side_a = num_check('Side A: ', float)
            if hyp < side_a:
                print('Your hypotenuse must be greater than Side A.')
            else:
                break
        answer = (math.sqrt(hyp ** 2 - side_a ** 2))
    print(f'Your answer is {answer}')

else:
