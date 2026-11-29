import turtle

game = turtle.Screen()
ground = turtle.Turtle()
ground.up()
player = turtle.Turtle()
player.up()
player.pensize(10)
ground.speed(0)
player.speed(0)
leftRelease = "true"
rightRelease = "true"
leftVel = 1 
rightVel = 1 
downVel = 1
upVel = 1
chargeVel = 0
chargeRelease = "true"
playerDir = "none"
airborne = "false"
start = "true"
ground.setpos(-200,-10)
ground.down()
ground.begin_poly()
ground.begin_fill()
ground.fd(4000)
ground.rt(90)
ground.fd(2000)
ground.rt(90)
ground.fd(4000)
ground.rt(90)
ground.fd(2000)
ground.end_fill()
ground.end_poly()
collisionBox = ground.get_poly()
game.register_shape("floor", collisionBox)
ground.shape("floor")
ground.up()
ground.setpos(-1000, 0)

player.begin_poly()
player.fd(20)
player.right(90)
player.fd(10)
player.right(90)
player.fd(40)
player.right(90)
player.fd(10)
player.right(90)
player.fd(20)
player.end_poly()
playerChar = player.get_poly()
game.register_shape("charging", playerChar)

player.begin_poly()
player.fd(10)
player.left(90)
player.fd(10)
player.left(90)
player.fd(20)
player.left(90)
player.fd(20)
player.left(90)
player.fd(20)
player.left(90)
player.fd(10)
player.left(90)
player.fd(10)
player.end_poly()
playerChar = player.get_poly()
game.register_shape("idle", playerChar)
player.shape("idle")
player.setpos(0, 0)


    

def fullReset():
    player.setpos(0, 0)



#move
def checkAirborne():
    global airborne
    global downVel
    if player.ycor() <= 0:
        airborne = "false"
        player.sety(ground.ycor())
    else:
        airborne = "true"


def slowfall():
    global downVel
    global airborne
    global upVel
    global rightRelease
    global rightVel
    global leftRelease
    global leftVel
    global playerDir
    
    while airborne == "true":
        checkAirborne()
        player.color("orange")
        downVel = 2
        player.sety(player.ycor() - downVel)
        if rightRelease == "false":
            playerDir == "right"
            if rightVel < 10:
                rightVel += 2
            else:
                rightVel = 10 
            player.rt(11.25*rightVel)
            player.setx(player.xcor() + rightVel)
            checkAirborne()
            print("right:", rightVel)
        if leftRelease == "false":
            playerDir == "left"
            if leftVel < 10:
                leftVel += 2
            else:
                leftVel = 10 
            player.lt(11.25*leftVel) 
            player.setx(player.xcor() - leftVel)
            checkAirborne()
            print("left:", leftVel)
        player.shape("idle")
    player.color("black")
    
            

        
def go_right(): 
    global rightRelease
    global rightVel
    global airborne
    global playerDir
    rightRelease = "false"
    
    if chargeRelease == "false":
        return
    if airborne == "true":
        return
    player.shape("idle")
    while rightRelease == "false" and airborne == "false":
        playerDir == "right"
        if rightVel < 10:
            rightVel += 2
        else:
            rightVel = 10
        player.rt(11.25*rightVel)    
        player.setx(player.xcor() + rightVel)
        checkAirborne()
        player.shape("idle")

        print("right:", rightVel)
    
    player.setheading(0)

def go_left(): 
    global leftRelease
    global leftVel
    global airborne
    global playerDir
    leftRelease = "false"
    if chargeRelease == "false":
        return
    if airborne == "true":
        return
    player.shape("idle")
    while leftRelease == "false" and airborne == "false":
        playerDir == "left"
        
        if leftVel < 10:
            leftVel += 2
        else:
            leftVel = 10
        player.lt(11.25*leftVel)    
        player.setx(player.xcor() - leftVel)
        checkAirborne()
        player.shape("idle")
        print("left:", leftVel)
    
    player.setheading(0)


def stop_right():
    global rightRelease
    global rightVel
    rightRelease = "true"
    rightVel = 2
    checkAirborne()

    
def stop_left():
    global leftRelease
    global leftVel
    leftRelease = "true"
    leftVel = 2
    checkAirborne()


def launch():
    global upVel
    global airborne
    global chargeRelease
    print(airborne)
    if airborne == "true":
        return
    if chargeRelease == "false":
        return
    airborne = "true"
    upVel = 50
    for ascending in range(15):
        if chargeRelease == "false":
            break
        upVel /= 1.25 
        player.sety(int(player.ycor()) + upVel)
    upVel = 0
    slowfall()
    
#new disaster
def start_charge():
    global chargeRelease
    global downVel
    global chargeVel
    global airborne

    chargeRelease = "false"
    while chargeRelease == "false" and airborne == "true":
        checkAirborne()
        if downVel < 20:
            downVel += 2
        player.sety(player.ycor() - downVel)
        chargeVel += 1

    chargeGrounded()

    
def chargeGrounded():
    global chargeRelease
    global chargeVel
    global airborne
    global leftRelease
    global rightRelease
    global playerDir
    checkAirborne()

    while chargeRelease == "false" and airborne == "false":
        player.setheading(90)
        player.shape("charging")
        if chargeVel >= 10:
            player.color("purple")
            
        if rightRelease == "false":
            playerDir == "right"
            player.setx(player.xcor() + 2)
            
        if leftRelease == "false":
            playerDir == "left"
            player.setx(player.xcor() - 2)

        

def release_charge():    
    global chargeRelease
    global chargeVel
    global leftRelease
    global rightReleas
    global playerDir
    
    player.shape("idle")
    player.setheading(0)
    chargeRelease = "true"
    if chargeVel >= 10:
        if leftRelease == "false":
            player.down()
            player.setx(player.xcor() - 300)
            player.up()
        
        elif rightRelease == "false":
            player.down()
            player.setx(player.xcor() + 300)
            player.up()
            
    player.color("black")
    chargeVel = 0
    player.clear()
    
    
while start == "true":
    checkAirborne()        
    slowfall()

    print("y:", player.ycor())
    print("x:", player.xcor())
    print("ground y:", ground.ycor())
    print("ground x:", ground.xcor())
    print("in the air?", airborne)
    print("not charging?", chargeRelease)
    print("charge velocity", chargeVel)

    game.onkey(fullReset, "r")
    game.onkeypress(go_right, "Right")
    game.onkeypress(go_left, "Left")
    game.onkeypress(start_charge, "Down")
    game.onkeypress(launch, "space")
    game.onkeyrelease(stop_right, "Right")
    game.onkeyrelease(stop_left, "Left")
    game.onkeyrelease(release_charge, "Down")
    game.listen()

turtle.bye()
turtle.done()