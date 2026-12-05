import pygame
pygame.init()
pygame.mixer.init()
musicaescolhida = input('Digite o nome da musica que você quer tocar(com .mp3 no final: ')
pygame.mixer.music.load(musicaescolhida)
pygame.mixer.music.play()
pygame.event.wait()
o = input('Pressione enter para sair')
exit()
