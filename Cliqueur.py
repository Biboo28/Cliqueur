from ion import *
from kandinsky import *
from time import *

xscore=155
comp=10
u=2
infini=True
score=0
textw=True
scoreb=False
niv_auto=0
nb_clique_auto=1
time_auto=1.5
clock=monotonic()
cout_auto_clic=10
cout_clic=10
archcomp=0
empl=None

def storeb():
  draw_string("store",135,172,'black','pink')

def storew():
  draw_string("store",135,172,'white','pink')

def cliqueb():
  draw_string(str(score),xscore,70,'black','pink')

def cliquew():
  draw_string(str(score),xscore,70,'white','pink')

def auto_cliqueb():
  draw_string("Auto cliqueur",20,20,'black','pink')

def auto_cliquew():
  draw_string("Auto cliqueur",20,20,'white','pink')

def storecliqueb():
  draw_string("Clique",20,60,'black','pink')

def storecliquew():
  draw_string("Clique",20,60,'white','pink')

def auto_cliqueur():
  global niv_auto
  global nb_clique_auto
  global clock
  global time_auto
  global score
  global comp
  global xscore
  if niv_auto>=1:
    if nb_clique_auto>=1:
      if monotonic()-clock>=time_auto:
        clock=monotonic()
        score+=nb_clique_auto
        if scoreb==True:
          cliqueb()
        if score>=comp:
          comp=comp*10
          xscore-=5
  return xscore,comp,score,clock

fill_rect(0,0,320,222,'pink')
storeb()
cliqueb()

while infini==True:
  if keydown(KEY_UP)==True or textw==True:
    textw=False
    clique=True
    while clique==True:
      draw_string(str(score),xscore,70,'white','pink')
      storeb()
      auto_cliqueur()
      if keydown(KEY_OK)==True:
        score+=1
        if score>=comp:
          comp=comp*10
          xscore-=5
        cliquew()
        while keydown(KEY_OK)==True:
          auto_cliqueur()
          cliquew()
          u=2
          if niv_auto>=1:
            if nb_clique_auto>=1:
              if monotonic()-clock>=1:
                clock=monotonic()
                score+=nb_clique_auto
      if keydown(KEY_DOWN)==True:
        cliqueb()
        scoreb=True
        clique=False
  if keydown(KEY_DOWN)==True:
    selectstore=True
    storew()
    while selectstore==True:
      auto_cliqueur()
      if keydown(KEY_OK)==True:
        fill_rect(xscore,70,500,15,'pink')
        fill_rect(135,172,50,15,'pink')
        draw_string("Auto cliqueur",20,20,'white','pink')
        storecliqueb()
        auto_cliquew=True
        store=True
        scoreb=False
        while store==True:
          while keydown(KEY_OK)==True:
            auto_cliqueur()
            u=2
          auto_cliqueur()
          if keydown(KEY_SHIFT)==True or keydown(KEY_BACKSPACE)==True:
            fill_rect(0,0,320,240,'pink')
            textw=True
            store=False
            selectstore=False
            auto_cliquew=False
          if auto_cliquew==True:
            draw_string("Permet d'avoir",170,20,'black','pink')
            draw_string("1 clique",170,40,'black','pink')
            draw_string("automatique",170,60,'black','pink')
            draw_string("par seconde.",170,80,'black','pink')
            draw_string("Cout: ",170,110,'black','pink')
            draw_string(str(cout_auto_clic),230,110,'black','pink')
            if keydown(KEY_OK)==True:
              if score<cout_auto_clic:
                fill_rect(0,0,400,400,'pink')
                draw_string("T'es trop pauvre",20,20,'black','pink')
                while keydown(KEY_OK)==True:
                  if keydown(KEY_OK)==False:
                    break
                while u==2:
                  if keydown(KEY_OK)==True:
                    textw=True
                    store=False
                    selectstore=False
                    auto_cliquew=False
                    fill_rect(20,20,160,20,'pink')
                    break
              elif score>=cout_auto_clic:
                score-=cout_auto_clic
                archcomp=comp
                while empl==True:
                  if score/comp<0:
                    comp/=10
                  if score/comp>=0:
                    empl=True
                cout_auto_clic*=1.7
                cout_auto_clic=int(cout_auto_clic)
                if niv_auto==0:
                  u=2
                time_auto=time_auto/1.5
                niv_auto+=1
                fill_rect(0,0,320,240,'pink')
                textw=True
                store=False
                selectstore=False
                auto_cliquew=False
            if keydown(KEY_DOWN)==True:
              auto_cliqueb()
              storecliquew()
              auto_cliquew=False
              cliquew=True
              fill_rect(170,20,400,400,'pink')
          if cliquew==True:
            draw_string("Permet d'avoir",170,20,'black','pink')
            draw_string("1 clique",170,40,'black','pink')
            draw_string("supplementaire",170,60,'black','pink')
            draw_string("par clique",170,80,'black','pink')
            draw_string("Cout: ",170,110,'black','pink')
            draw_string(str(cout_auto_clic),230,110,'black','pink')
            if keydown(KEY_UP)==True:
              draw_string("Auto cliqueur",20,20,'white','pink')
              storecliqueb()
              auto_cliquew=True
              cliquew=False
              fill_rect(170,20,400,400,'pink')
            if keydown(KEY_OK)==True:
              if score<cout_clic:
                fill_rect(0,0,400,400,'pink')
                draw_string("T'es trop pauvre",20,20,'black','pink')
                while keydown(KEY_OK)==True:
                  if keydown(KEY_OK)==False:
                    break
                  while u==2:
                    if keydown(KEY_OK)==True:
                      textw=True
                      store=False
                      selectstore=False
                      auto_cliquew=False
                      fill_rect(20,20,160,20,'pink')
                      break
                if score>=cout_clic:
                  score-=cout_clic
                  archcomp=comp
                  while empl==True:
                    if score/comp<0:
                      comp/=10
                    if score/comp>=0:
                      empl=True
                  cout_clic*=1.7
                  cout_clic=int(cout_clic)
                  if niv_auto==0:
                    u=2
                  time_auto=time_auto/1.5
                  niv_auto+=1
                  fill_rect(0,0,320,240,'pink')
                  textw=True
                  store=False
                  selectstore=False
                  auto_cliquew=False
      if keydown(KEY_UP)==True:
        storeb()
        selectstore=False