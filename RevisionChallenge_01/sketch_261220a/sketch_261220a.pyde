<<<<<<< Updated upstream
size(750,500)
rectMode(CENTER)

head_x=90
head_y=90
head_width=65
head_length=80

ellipse(head_x,head_y,head_width,head_length)##Head

left_eye_x=head_x-15
left_eye_y=head_y-20

left_eye_width=10
left_eye_length=left_eye_width

ellipse(left_eye_x,left_eye_y,left_eye_width,left_eye_length)##Left eye
point(left_eye_x,left_eye_y)##Left eyeball

right_eye_x=head_x+15
right_eye_y=head_y-20

right_eye_width=left_eye_width
right_eye_length=left_eye_width

ellipse(right_eye_x,right_eye_y,right_eye_width,right_eye_length)##Right eye
point(right_eye_x,right_eye_y)##Right eyeball

nose_x=head_x
nose_y=head_y+10


line(nose_x,nose_y,nose_x,left_eye_x)

line(left_eye_x,right_eye_x,right_eye_x,right_eye_x)
=======
size(750,500)
rectMode(CENTER)

head_x=500
head_y=250
head_width=100
head_length=400

ellipse(head_x,head_y,head_width,head_length)##Head

left_eye_x=head_x-15*head_width/65
left_eye_y=head_y-20*head_length/80

left_eye_width=10*head_width/65
left_eye_length=left_eye_width

ellipse(left_eye_x,left_eye_y,left_eye_width,left_eye_length)##Left eye
point(left_eye_x,left_eye_y)##Left eyeball

right_eye_x=head_x+15*head_width/65
right_eye_y=head_y-20*head_length/80

right_eye_width=left_eye_width
right_eye_length=left_eye_width

ellipse(right_eye_x,right_eye_y,right_eye_width,right_eye_length)##Right eye
point(right_eye_x,right_eye_y)##Right eyeball

nose_x=head_x
nose_y=head_y+10*head_length/80


line(nose_x,nose_y,nose_x,left_eye_y)

mouth_x_starting=left_eye_x
mouth_x_end=right_eye_x
mouth_y=right_eye_y+35*head_length/80

line(mouth_x_starting,mouth_y,mouth_x_end,mouth_y)
>>>>>>> Stashed changes
