import random


friends = dict()

def lucky_feature(total):
    user_input = input("Do you want to use the \"Who is lucky?\" feature? Write Yes/No:")

    if user_input != "Yes":
        print("Noone is going to be lucky")
        return False

    else:
        lucky_friend = random.choice(list(friends.keys()))
        print(f"{lucky_friend} is the lucky one!")
        to_pay = round((total / (len(friends) - 1)), 2)
        for friend in friends.keys():
            if friend == lucky_friend:
                print("True")
                friends[friend] = 0
            else:
                friends[friend] += to_pay

        return True



def enter_amount():
    amount = int(input("Enter the total amount: "))
    return amount


def friends_amount():
    amount_friends = int(input("Enter the number of friends joining (including you):"))

    if amount_friends <= 0:
        print("No one is joining for the party")
        return
    else:
        print("Enter the name of every friend (including you), each on a new line:")
        for i in range(amount_friends):
            name = input(">")
            friends[name] = 0
        total_amount = enter_amount()
        use_lucky_feature = lucky_feature(total_amount)
        if use_lucky_feature:
            return
        else:
            friend_payment = round((total_amount / amount_friends), 2)
            for key in friends:
                friends[key] += friend_payment



friends_amount()
print(friends)