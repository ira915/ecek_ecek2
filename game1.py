import pygame
from sys import exit

pygame.init #inisialisasi pygame
screen = pygame.display.set_mode((700,400))
pygame.display.set_caption('loncat-loncat') #bisa dibilang title
clock = pygame.time.Clock() #pengatur waktu
font = pygame.font.Font(None, 50 ) #untuk ngubah font
bg_gameover = pygame.image.load('asset/bg_game_over.jpg')
bg_gameover_scale = pygame.transform.scale(bg_gameover, (700,400))
bg_gameover_y = -400

langit = pygame.image.load('asset/langit.jpg') #untuk munculin ga sllslspaskdkipwpakd;soe[dllooeoldlpwpwkd['ldksd[wkd[mbar bg
tanah = pygame.image.load('asset/tanah.jpg')
# text = font.render('skor :', False, 'white') #bisa dibilang ngebuat aseet textnya kek buat apa textnya. yang di ujung kiri itu apa yang mau dimasukin, tengah perhalus, kanan warna
gameover_text = font.render('GAME OVER', False, 'white')
restart_text = font.render('tekan spasi untuk mengulang', False, 'white')
dead_player = pygame.image.load('asset/diem.png')
dead_player_scale = pygame.transform.scale(dead_player, (150,150))
fade_alpha = 0
halangan = pygame.image.load('asset/halangan.png')
halangan_ukuran = pygame.transform.scale(halangan,(100,100))
halangan_kotak = halangan_ukuran.get_rect(bottomright = (600,365))

player =[
    pygame.image.load('asset/walk3.png'),
    pygame.image.load('asset/walk2.png')
] 

player_ukuran = [pygame.transform.scale(gambar,(100,100)) for gambar in player]  # untuk ngatur ukuran #img itu variabel sememtara mewakili satu gambar dari player cara bacanya python mulai dulu dari bagan for img.. lalu abis itu ke pygame transform bagian ini disebut syntax list comprehension 

player_index = 0 # bisa dibilang mulai dari gambar pertama dulu kenapa nggak 1 karena semua dimulai dari 0
player_tampil = player_ukuran[player_index]
player_kotak = player_tampil.get_rect(midbottom = (80,365)) # untuk ngebuat kotak disekelilingnya

game_aktif = True #semacem saklar selama true semua tetap jalan

player_gravitasi = 0

skor = 0 
sudah_dihitung = False

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit() #sebuah event untuk menutup jendela.
            exit()
        if event.type == pygame.KEYDOWN :
            if event.key == pygame.K_UP and player_kotak.bottom >= 365: # artinya saat tombol panah atas ditekan dan kotak karakter lagi di tanah dia langsung naik -20
                player_gravitasi = -15 #ngatur tinggi lompatan
            if event.key == pygame.K_SPACE and not game_aktif :
                game_aktif = True
                halangan_kotak.left = 700
                player_kotak.midbottom = (80, 365)
                player_gravitasi = 0
                skor = 0
                sudah_dihitung = False
                bg_gameover_y = -400
                fade_alpha = 0
    
    screen.blit(langit,(0,0))
    screen.blit(tanah,(0,350)) #untuk munculin sekaligus ngatur tata letak. kiri lebar kanan tinggi. sistemnya kek grafik kartesius x,y
    text = font.render(f'skor : {skor}', False, 'white')
    screen.blit(text,(250,150))
    if game_aktif:
        halangan_kotak.x -=10 #untuk ngebuat dia gerak ke kiri tapi dengan kotak
        if halangan_kotak.right <= 0: # reset halangan
            halangan_kotak.left = 700 # untuk perulangan
            sudah_dihitung = False
    
        player_gravitasi += 0.5 #seberapa cepat grafitasi narik turun tiap frame
        player_kotak.y += player_gravitasi #posisi player digerakkan sesuai kecepatan dari negatif ke positif
        if player_kotak.bottom >= 365: #biar player netap ditanah setelah loncat
            player_kotak.bottom = 365
        
        if player_kotak.bottom == 365: #karena ada ini dijalaninnya pas player lagi ada di tanah
            player_index += 0.1 # kecepatan ganti frame 
            if player_index >= len (player_ukuran): #len untuk ngitung berapa item di list player kenapa nggak dibuat player_index >= 2 karena nggak ada gambar kedua adanya 0,1 ini bisa nyebabkan error kalo kita buat demikian
                player_index = 0
            player_tampil = player_ukuran[int(player_index)] #int untuk membulatkan karena player index itu desimal
        else:
            player_tampil = player_ukuran[0]

        if player_kotak.inflate(-90,-90).colliderect(halangan_kotak.inflate(-20,-20)): #fungsi buat ngecek apakah dua kotak ini tabrakan #inflate pengecil kotak
            game_aktif = False #begitu ketabrak bakal false atau semua bakal berenti total

        if halangan_kotak.right < player_kotak.left and not sudah_dihitung: #artinya sisi kanan halangan udah lewat sisi kiri player dan belum sudah terhitung skor nambah # not itu artinya lawan dari suatu kondisi
            skor += 1 
            sudah_dihitung = True
        
        screen.blit(halangan_ukuran,halangan_kotak) # sengaja di letak diluar biar gambar tetap ada
        screen.blit(player_tampil,player_kotak)
    
       
    else :
        if bg_gameover_y < 0:
            bg_gameover_y +=9 #kecepatan bg game overnya turun
            if bg_gameover_y > 0: 
                bg_gameover_y = 0
            
        screen.blit(bg_gameover_scale, (0, bg_gameover_y))

        if bg_gameover_y == 0: #cuma mulai fade kalo bg dah penuh
            if fade_alpha < 255:
                fade_alpha += 5 #kecepatan fadenya
            gameover_text.set_alpha(fade_alpha)
            dead_player_scale.set_alpha(fade_alpha)
            restart_text.set_alpha(fade_alpha)

            
            screen.blit(gameover_text,(270, 50))
            screen.blit(dead_player_scale, (290, 100))
            screen.blit(restart_text(150,300))
                 

    
    
    
    

    pygame.display.update()
    clock.tick(60)

    #notes : kalo misal angka kecepatan turun grafitasinya diedit yang ngatur seberapa tingginya juga harus diedit kalo misal cuman kecepatannya aja yang edit tingginya bakal tinggi banget.