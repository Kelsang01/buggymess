11/16/23 > 11/27/23 

I plan on making a 2D platformer and I’m getting started by importing turtle and random. I’ll research and implement a way to create a physical 2D floor and a character/object the player can control. 

Okay turns out I need to actually make a window to play the game in. 

I need to choose between pygame or turtle but pygame isnt installed. 

Using turtle I copy and pasted some basic code from a snake game I found online and adjusted it so the player can control where the “snake” can go without being forced to move in a direction. 

I learned a lot about turtle on geeksforgeeks website 

Instead of using forward left and right functions I used setpos/setx/sety. I would take the turtles current position and subtract or add to it depending on if the user is making inputs 

Okay problem, I can get the turtles position with turtle.pos, but it only gives it to me in (0.00,0.00) format. I’m struggling with actually taking the x and y value out of turtle.pos so I can manipulate the turtles position with setx and sety. 

-player.setx(player.pos(x) + 10)) add 10 only to the x value 

Okay so apparently you can get the turtle x and y positions separate using xcor and ycor, nice. 

I’ve made functions that fire when right, (go right), left (go left), and spacebar (jump) are pressed, they are the bare essentials to a platformer. 

I’ve also made a gravity function that pulls the user back to the imaginary ground in the middle of the screen, although im running into many of the same problems I did in my code.org middle school days. 

One of these problems is the small delay between a held down key press and the incoming flow of repeated inputs. For example: k(1 second delay)kkkkkkkkkkkkkkkkkkkkkkkkkkkkkk 

This is normally to prevent several inputs from a single tap of a key, but it’s messing up the smooth movement I had planned out for the player. (hold left>player goes left by 0.1 units>awkward pause>player smoothly speeds up from 0.1 units to 0.5 > 1 >2.5>3>3.5>4>5.5, moving towards the left. 

I’m going to have to swap out the onkeypress function I found for onkey, and then a onkeyrelease function that fires automatically once the key is released. 

There are too many things that need to be processed. I need to learn multithreading, this is mainly because the player cannot be affected by both jumping/gravity while moving left and right. 

Okay im not learning multithreading, I will have to just work with the limitations of my knowledge of python currently. The game can still be a platformer, I just can’t implement inputting more than one command at a time. Ex: I can’t input moving left or right while jumping, 
