import cv2
import face_recognition as fr
import os
import cvzone

nomes = []
encods = []

lista = os.listdir('Homens')

for arquivo in lista:
    img = cv2.imread(f'Homens/{arquivo}')
    img = cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
    encods.append(fr.face_encodings(img)[0])
    nomes.append(os.path.splitext(arquivo)[0])

print('Base Carregada!')

video = cv2.VideoCapture(1)

while True:
    check,img = video.read()

    cv2.imshow('IMG', img)
    cv2.waitKey(1)