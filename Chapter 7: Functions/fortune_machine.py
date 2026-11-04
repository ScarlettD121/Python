#Scarlett Dowdle
#October 30, 2026
#DESCRIPTION: use util file to call functions and tell fourtunes
import fortune_util

fortune_util.get_directions()

#--------------------------------------------------
#Welcome to the Fortune Telling Machine

#The instructions are simple - you may request one
#fortune, you  may request multiple fortunes, or you
#may request to quit.

#Please enjoy your fortune(s)! But beware! When you use
#the Fortune Telling Machine, you get what you get and
#you don't get upset!

fortune_util.dashes()
#--------------------------------------------------
print("ONE FORTUNE:")
#ONE FORTUNE:
fortune_util.get_one_fortune()
# #Random Fortune


fortune_util.dashes()
#--------------------------------------------------
print("MULTIPLE FORTUNES:")
#MULTIPLE FORTUNES:
num_fortunes = int(input('How many fortunes would you like? '))
print()
fortune_util.get_multiple_fortunes(num_fortunes)
# user inputed number of Random fortunes

fortune_util.dashes()
fortune_util.quit()