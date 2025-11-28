
print("I love animals!")
print("Let's check out the animals...")
print("The deer looks fine.")
print("The lion looks healthy.")

camel = r"""
The camel habitat...
 ___.-''''-.
/___  @    |
',,,,.     |         _.'''''''._
     '     |        /           \
     |     \    _.-'             \
     |      '.-'                  '-.
     |                               ',
     |                                '',
      ',,-,                           ':;
           ',,| ;,,                 ,' ;;
              ! ; !'',,,',',,,,'!  ;   ;:
             : ;  ! !       ! ! ;  ;   :;
             ; ;   ! !      ! !  ; ;   ;,
            ; ;    ! !     ! !   ; ;     
            ; ;    ! !    ! !     ; ;
           ;,,      !,!   !,!     ;,;
           /_I      L_I   L_I     /_I
Look at that!"""

lion = r"""
The lion habitat...
     ,/^\'-~-`/^\,
    {(3)       (E)}
  ,(- __\     /__ -),
,{    =*.;   ;.*=    },
{   /   \  |  /   \   ),
` /      / | \      \  }
` /  -~~(.,Y,.)~~-  \  }
{  /     (^"^)     \  }'
`{,  /     ~     \  ,}'
 \`{\_/         \_/}'/
  >_ _`\,,/|\,,/'_ _<
 `(}(}(} `~-~' {){){)'
The Lion is roaring!"""

deer = r"""
The deer habitat...
   /|       |\
`__\\       //__'
   ||      ||
 \__`\     |'__/
   `_\\   //_'
   _.,:---;,._
   \_:     :_/
     |@. .@|
     |     |
     ,\.-./ \
     ;;`-'   `---__________-----.-.
     ;;;                         \_\
     ';;;                         |
      ;    |                      ;
       \   \     \        |      /
        \_, \    /        \     |\
          |';|  |,,,,,,,,/ \    \ \_
          |  |  |           \   /   |
          \  \  |           |  / \  |
           | || |           | |   | |
           | || |           | |   | |
           | || |           | |   | |
           |_||_|           |_|   |_|
          /_//_/           /_/   /_/
Pretty good!"""

goose = r"""
The goose habitat...
      _ __/\
  /\_\      \
 |           \
 |             \           ___
  \             \        /  _ \
 _|              \      {  ( \^)
 \                \     \  \  \|
  \                \     \  \
  --                \ ____)  \
 \                            \
  |                           )
___\_________________________/____________
Beautiful!"""

bat = r"""
The bat habitat...
_________________               _________________
 ~-.              \  |\___/|  /              .-~
     ~-.           \ / o o \ /           .-~
        >           \\  W  //           <
       /             /~---~\             \
      /_            |       |            _\
         ~-.        |       |        .-~
            ;        \     /        i
           /___      /\   /\      ___\
                ~-. /  \_/  \ .-~
                   V         V
It`s doing fine."""

rabbit = r"""
The rabbit habitat...
                      /|      __
*             +      / |   ,-~ /             +
     .              Y :|  //  /                .         *
         .          | jj /( .^     *
               *    >-"~"-v"              .        *        .
*                  /       Y
   .     .        jo  o    |     .            +
                 ( ~T~     j                     +     .
      +           >._-' _./         +
               /| ;-"~ _  l
  .           / l/ ,-"~    \     +
              \//\/      .- \
       +       Y        /    Y
               l       I     !
               ]\      _\    /"\
              (" ~----( ~   Y.  )
It looks fine!"""


animals_list = [camel, lion, deer, goose, bat, rabbit]

def get_animal():
    """This function returns the animal's ASCII."""
    while True:
        print("Please enter the number of the habitat you would like to view: ")
        animal_to_get = input(">").strip().lower()
        if animal_to_get == "exit":
            print("See you later!")
            break
        else:
            number_of_animal = int(animal_to_get)
            if 0 <= number_of_animal < len(animals_list):
                print(animals_list[number_of_animal])
            else:
                print("Sorry, this number is out of range.")


get_animal()

