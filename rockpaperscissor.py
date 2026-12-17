import random
def rock_paper_scissors():
    print("Welcome to Rock, Paper, Scissors!")
    while True:
        user=input("Enter rock, paper or scissors:")
        possible_actions=("rock","paper","scissors")

        computer=random.choice(possible_actions)

        print("You chose",user,"and computer chose",computer)

        if user==computer:
            print("Both chose",user,"it's a tie")

        elif user=="rock":
            if computer=="scissors":
                print("rock smashes scissors, you win!")
            else:
                print("paper covers rock, you lose!")

        elif user=="paper":
            if computer=="rock":
                print("Paper covers rock, you win!")
            else:
                print("Scissors cut paper, you lose!")
    
        elif user=="scissors":
            if computer=="paper":
                print("Scissors cut paper, you win!")
            else:
                print("Rock smashes scissors, you lose!")


        play_again=input("Do you want to play again(y/n):")
        if play_again !="y":
            break
if __name__=="__main__":
    rock_paper_scissors()


        
