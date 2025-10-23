#importing the module
import turtle

# this part is for setting the stuff we need in order to make a window
wind = turtle.Screen() # starting the window
wind.title("welcome to ping bong game") # setting the title of the window
wind.bgcolor("black") # setting the color of the window
wind.setup(width=800,height=600) # we set the height and the width of the window
wind.tracer(0) # stops the window from updating on its own

# in this part we are making the midrabs and ball
#madrab1
madrab1 = turtle.Turtle() #inailizies turtle(object)
madrab1.speed(0)  # set the speed of the animation
madrab1.shape("square") # making how we want the object to looks like
madrab1.color("blue") # the color of the object
madrab1.shapesize(stretch_wid=5 , stretch_len=1) # setting the shapesize of the object its len and its wid
madrab1.penup() # it stops the object from drawing lines while our shape on the move
madrab1.goto(-350,0) # set the position of the object

#madrab2
madrab2 = turtle.Turtle()
madrab2.speed(0)
madrab2.shape("square")
madrab2.color("red")
madrab2.shapesize(stretch_wid=5 , stretch_len=1)
madrab2.penup()
madrab2.goto(350,0)

#ball
ball = turtle.Turtle()
ball.speed(0)
ball.shape("square")
ball.color("yellow")
ball.penup()
ball.goto(0,0)
ball.dx = 0.30
ball.dy = 0.30
# making the score
score1=0
score2=0
score = turtle.Turtle()
score.speed(0)
score.color("white")
score.penup()
score.hideturtle()
score.goto(0,260)
score.write("player1: 0 player2: 0" ,align="center", font=("courier,24,normal"))

# functions in order to move up our objects
def madrab1_up(): # function where we store all the codes inside it
    y = madrab1.ycor() # get the y coordinates of madrab1
    y += 20 # set the y to increase by 20
    madrab1.sety(y) # change the old y coordinates to the new y coordinates
def madrab1_down():
    y = madrab1.ycor()
    y -= 20 # set the y to decrease by 20
    madrab1.sety(y)
def madrab2_up():
    y = madrab2.ycor()
    y += 20
    madrab2.sety(y)
def madrab2_down():
    y = madrab2.ycor()
    y -= 20
    madrab2.sety(y)
# keyboard bindings
wind.listen() # you inform the window to expect  keyboard input
wind.onkeypress(madrab1_up,"w") #whenever we prees "w" the function madrab1 is invoked
wind.onkeypress(madrab1_down,"s")
wind.onkeypress(madrab2_up,"Up")
wind.onkeypress(madrab2_down,"Down")
# this part for the main game loop
while True:
    wind.update() # it updates the screen every time the loop runs

    # move the ball
    ball.setx(ball.xcor() + ball.dx) #ball starts at 0 and everytime loop runs----->+2.5x
    ball.sety(ball.ycor() + ball.dy) #ball starts at 0 and everytime loop runs----->+2.5x
    #boarder check , top border = 300px , bottom border= -300px , ball= 20px
    if ball.ycor() > 290: #if ball at top border
        ball.sety(290) #set y coordinates +290
        ball.dy *= -1 #reversing the direction of the ball,+2.5---->-2.5
    if ball.ycor() < -290: #if ball is at the bottom
        ball.sety(-290)
        ball.dy *= -1 # from -2.5---->+2.5

    if ball.xcor() > 390: #if ball is at right border
        ball.goto(0,0) #return the ball to the center
        ball.dx *= -1 # reversing the direction of the ball,+2.5---->-2.5
        score1 += 1
        score.clear()
        score.write("player1: {} player2: {}".format(score1,score2), align="center", font=("courier,24,normal"))

    if ball.xcor() < -390: # if ball is at left border
        ball.goto(0,0) #return the ball to the center
        ball.dx *= -1  #from -2.5---->+2.5
        score2 +=1
        score.clear()
        score.write("player1: {} player2: {}".format(score1,score2), align="center", font=("courier,24,normal"))

    #ball and padel collision
    if (ball.xcor() > 340 and ball.xcor() < 350) and (ball.ycor() <madrab2.ycor()+40 and ball.ycor()>madrab2.ycor()-40):
        ball.setx(340)
        ball.dx *= -1

    if (ball.xcor() < -340 and ball.xcor() > -350) and (ball.ycor() < madrab1.ycor() + 40 and ball.ycor() > madrab1.ycor() - 40):
        ball.setx(-340)
        ball.dx *= -1






