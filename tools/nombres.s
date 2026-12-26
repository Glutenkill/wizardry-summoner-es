@ Nombres largos: ficha {0x2FF0,id,0xFFFF} en RAM -> TABLA[id]
.syntax unified
.thumb
.org 0
@ 0x00 copia(r0=destino r1=origen)   sustituye a 803d738
copia:
    push {r4,r5,lr}
    ldr r4,=0x083a3000
    cmp r1,r4
    blo normal
    ldr r4,=0x083f0000
    cmp r1,r4
    bhs normal
    movs r2,#0              @ longitud
    ldr r5,=0xffff
1:  lsls r3,r2,#1
    ldrh r3,[r1,r3]
    cmp r3,r5
    beq 2f
    adds r2,#1
    cmp r2,#40
    blo 1b
2:  cmp r2,#11
    bls normal
    ldr r3,=0x2ff0
    strb r3,[r0]
    lsrs r3,r3,#8
    strb r3,[r0,#1]
    subs r1,#4
    ldrh r3,[r1]            @ id guardado antes del texto
    strb r3,[r0,#2]
    lsrs r3,r3,#8
    strb r3,[r0,#3]
    movs r3,#0xff
    strb r3,[r0,#4]
    strb r3,[r0,#5]
    b fin
normal:
    movs r4,#0
    ldr r5,=0xffff
3:  ldrb r2,[r1,#1]
    lsls r2,r2,#8
    ldrb r3,[r1]
    orrs r2,r3
    strb r3,[r0]
    lsrs r3,r2,#8
    strb r3,[r0,#1]
    adds r0,#2
    adds r1,#2
    cmp r2,r5
    beq fin
    adds r4,#1
    cmp r4,#11
    bls 3b
    movs r3,#0xff
    strb r3,[r0]
    strb r3,[r0,#1]
fin:
    pop {r4,r5}
    pop {r0}
    bx r0
    .pool
.balign 4
@ resuelve r0 -> r0 (usa r1,r2)  hoja
resuelve:
    ldrb r1,[r0]
    cmp r1,#0xf0
    bne 4f
    ldrb r1,[r0,#1]
    cmp r1,#0x2f
    bne 4f
    ldrb r1,[r0,#2]
    ldrb r2,[r0,#3]
    lsls r2,r2,#8
    orrs r1,r2
    ldr r2,=2041
    cmp r1,r2
    bhs 4f
    lsls r1,r1,#2
    ldr r2,=0x083a1000
    ldr r0,[r2,r1]
4:  bx lr
    .pool
.balign 4
.global mide
@ mide(r0) -> longitud (11 en RAM, 15 en textos propios)  sustituye a 803d70c
mide:
    push {r4,r5,lr}
    adds r5,r0,#0
    bl resuelve
    movs r4,#11
    lsrs r1,r0,#16
    ldr r2,=0x083a
    subs r1,r1,r2
    cmp r1,#0x50
    bhs 5f
    movs r4,#15
5:  movs r3,#0
6:  ldrb r1,[r0]
    ldrb r2,[r0,#1]
    lsls r2,r2,#8
    orrs r1,r2
    ldr r2,=0xffff
    cmp r1,r2
    beq 7f
    adds r0,#2
    adds r3,#1
    cmp r3,r4
    blo 6b
7:  adds r0,r3,#0
    pop {r4,r5}
    pop {r1}
    bx r1
    .pool
.balign 4
.global pon1
@ dentro de 803c078 (sustituye mov r8,r0 / adds r6,r2,#0)
pon1:
    push {r0,r1,r3,lr}
    mov r8,r0
    adds r0,r2,#0
    bl resuelve
    adds r6,r0,#0
    pop {r0,r1,r3,pc}
.global pon2
@ dentro de 803c14c (sustituye mov r8,r0 / adds r7,r2,#0)
pon2:
    push {r0,r1,r3,lr}
    mov r8,r0
    adds r0,r2,#0
    bl resuelve
    adds r7,r0,#0
    pop {r0,r1,r3,pc}
.balign 4
.global letra
@ teclado: letra(r0=columna, r1=fila*2, r2=tabla) -> codigo bajo el cursor
@ filas con {x}: busca la letra cuya x es columna*8; si no, comportamiento original
letra:
    push {r4,r5}
    lsls r1,r1,#2
    ldr r1,[r1,r2]
    ldrh r2,[r1]
    lsrs r3,r2,#8
    cmp r3,#0x80
    beq 2f
    lsls r0,r0,#1
    ldrh r0,[r1,r0]
    b 9f
2:  lsls r0,r0,#3          @ x buscada
    ldr r4,=0xffff
3:  ldrh r2,[r1]
    adds r1,#2
    cmp r2,r4
    beq 8f
    lsrs r3,r2,#8
    cmp r3,#0x80
    bne 3b
    movs r3,#0xff
    ands r2,r3
    cmp r2,r0
    bne 3b
    ldrh r0,[r1]
    lsrs r3,r0,#15
    beq 9f
8:  movs r0,#0
9:  pop {r4,r5}
    bx lr
    .pool
.balign 4
.global azar
@ al validar el nombre de un personaje nuevo: si está vacío, pone uno al azar (tabla en 0x3F8000)
azar:
    push {r0}
    ldr r1,=0x03000880
    ldrh r2,[r1]
    ldr r3,=0xffff
    cmp r2,r3
    bne 5f
    ldr r2,=0x04000006
    ldrh r2,[r2]
    movs r3,#15
    ands r2,r3
    lsls r2,r2,#5
    ldr r3,=0x083f8000
    adds r3,r3,r2
6:  ldrh r2,[r3]
    strh r2,[r1]
    adds r1,#2
    adds r3,#2
    ldr r0,=0xffff
    cmp r2,r0
    bne 6b
5:  pop {r0}
    push {r4,r5,r6,lr}
    adds r1,r0,#0
    adds r1,#0x57
    ldrb r1,[r1]
    ldr r3,=0x0804ddc1
    bx r3
    .pool
.balign 4
.global nombre2
@ START con el nombre vacío: copia un nombre de la tabla (0x3F8000) en r1; devuelve longitud-1
nombre2:
    push {r4,lr}
    ldr r2,=0x04000006
    ldrh r2,[r2]
    ldr r3,=0x04000004
    ldrh r3,[r3]
    eors r2,r3
    movs r3,#15
    ands r2,r3
    lsls r2,r2,#5
    ldr r3,=0x083f8000
    adds r3,r3,r2
    movs r0,#0
    ldr r4,=0xffff
7:  ldrh r2,[r3]
    cmp r2,r4
    beq 8f
    strh r2,[r1]
    adds r1,#2
    adds r3,#2
    adds r0,#1
    b 7b
8:  subs r0,#1
    pop {r4}
    pop {r1}
    bx r1
    .pool
.balign 4
