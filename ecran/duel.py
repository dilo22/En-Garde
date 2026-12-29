"""Vue Tk du plateau. Toutes les coordonnées sont en unités 1440 × 810."""
from pathlib import Path
import tkinter as tk
from PIL import Image, ImageTk

ASSETS = Path(__file__).resolve().parents[1] / "images" / "duel"
INK, WHITE, MUTED = "#050f23", "#f7f9ff", "#9dacc5"
TEAM = ("#075bf5", "#e9213c")
ACCENT = ("#56adff", "#ff687b")


class Duel(tk.Canvas):
    def __init__(self, window, game):
        super().__init__(window, background=INK, highlightthickness=0)
        self.game = game
        self.originals = [Image.open(ASSETS / (name + ".webp")).convert("RGBA")
                          for name in ("salle", "tireur0", "tireur1")]
        self.cache = {}
        self.selected = []
        self.hidden = False
        self.busy = False
        self.hover = None
        self.targets = {}
        self.scale = 1
        self.dx = self.dy = 0
        self.lunge = 0
        self.bind("<Configure>", lambda e: self.draw())
        self.bind("<Motion>", self.motion)
        self.bind("<Leave>", lambda e: self.point(None))
        self.bind("<Button-1>", lambda e: self.click(self.hit(e)))
        window.bind("<Key>", self.key)
        self.pack(fill="both", expand=True)

    def hit(self, event):
        x, y = (event.x-self.dx)/self.scale, (event.y-self.dy)/self.scale
        for key, (a, b, c, d) in self.targets.items():
            if a <= x <= c and b <= y <= d:
                return key

    def motion(self, event):
        self.point(self.hit(event))

    def point(self, key):
        if self.hover != key:
            self.hover = key
            self.config(cursor="hand2" if key is not None else "")
            self.draw()

    def key(self, event):
        k = event.keysym.lower()
        keys = {"space": "show", "a": "avancer", "r": "reculer", "t": "attaquer"}
        if k in ("1", "2", "3", "4", "5"):
            self.click(int(k)-1)
        elif k in keys:
            self.click(keys[k])

    def click(self, key):
        if self.busy or key not in self.targets:
            return
        if key == "show":
            self.hidden = False
        elif isinstance(key, int):
            if key in self.selected:
                self.selected.remove(key)
            elif self.game.multiple:
                self.selected.append(key)
            else:
                self.selected = [key]
        else:
            self.game.jouer(key, self.values())
            return
        self.draw()

    def values(self):
        return [self.game.joueur_actif.cartes[i].num for i in self.selected]

    def coords_scaled(self, points):
        return [v*self.scale + (self.dy if i%2 else self.dx) for i,v in enumerate(points)]

    def box(self, x, y, w, h, color, edge="", thick=1):
        self.create_rectangle(*self.coords_scaled((x,y,x+w,y+h)), fill=color,
                              outline=edge, width=max(1,thick*self.scale))

    def line(self, points, color, width=2):
        self.create_line(*self.coords_scaled(points), fill=color, width=max(1,width*self.scale))

    def text(self, x, y, value, size, color=WHITE, style="bold", anchor="center"):
        self.create_text(*self.coords_scaled((x,y)), text=value, anchor=anchor, fill=color,
                         font=("Arial", -max(8, round(size*self.scale)), style))

    def photo(self, i, x, y, w, h):
        size = (round(w*self.scale), round(h*self.scale))
        if i not in self.cache or self.cache[i][0] != size:
            img = self.originals[i].resize(size, Image.Resampling.LANCZOS)
            self.cache[i] = size, ImageTk.PhotoImage(img, master=self)
        self.create_image(*self.coords_scaled((x,y)), anchor="nw", image=self.cache[i][1])

    def foil(self, x, y, direction, color):
        self.line((x,y,x+direction*66,y-63),color,2)
        self.line((x-8*direction,y-9,x+9*direction,y+8),color,5)
        self.line((x,y,x-direction*14,y+13),color,5)

    def header(self, players):
        for i,p in enumerate(players):
            def side(x):
                return 1440-x if i else x
            for width, color in [(438,TEAM[i]),(433,INK),(337,TEAM[i])]:
                self.create_polygon(*self.coords_scaled((side(0),16,side(width),16,
                                    side(width-34),90,side(0),90)), fill=color)
            name = (p.prenom+" "+p.nom).upper()
            self.text(side(158),53,name,min(29,440//len(name)),style="bold italic")
            self.text(side(370),53,p.manche_gagnee,49,style="bold italic")
        self.text(720,42,"EN GARDE",54,style="bold italic")
        self.text(720,83,f"{self.game.label_niveau.value.upper()}    /    MANCHE {self.game.manche}",16,MUTED)

    def stage(self, pos):
        self.photo(0,0,108,1440,390)
        centers = [76+56*p for p in pos]
        # Le pied avant sert de repère. Aux extrémités, garder le corps dans le cadre.
        left = max(6,centers[0]-142)
        right = min(1134,centers[1]-158)
        if right-left < 240:
            left = max(6,min(894,(left+right-240)/2))
            right = left+240
        if self.game.joueur_actif is self.game.joueur1:
            left += self.lunge
        else:
            right -= self.lunge
        for i,x in enumerate((left,right)):
            offset = 0 if i==0 else 116
            self.create_oval(*self.coords_scaled((x+offset,424,x+offset+181,442)),
                             fill="#1d273d",outline="")
            self.photo(i+1,x,70,300,400)
        for x,y,d in ((left+172,243,1),(right+121,245,-1)):
            self.line((x,y,x+d*210,y-(26 if d==1 else 48)),WHITE,2)
        distance = round(abs(pos[1]-pos[0]))
        self.box(642,132,156,33,INK,"#445574")
        self.text(720,149,"TOUCHÉ !" if pos[0]==pos[1] else f"ÉCART   {distance}  {'CASE' if distance==1 else 'CASES'}",15)
        self.box(0,453,1440,52,"#0a1427")
        for j in range(23):
            color = TEAM[pos.index(j)] if j in pos else "#d7dfed"
            x = 48+56*j
            self.box(x,455,55,43,color)
            self.text(x+28,476,j+1,21,WHITE if j in pos else INK,"bold italic")

    def hand(self, index):
        game = self.game
        color = TEAM[index]
        accent = ACCENT[index]
        for x in (46,53,60):
            self.box(x,580,130,182,"#0d1d39","#8a9ab8",2)
        self.foil(98,678,1,WHITE)
        self.foil(152,678,-1,WHITE)
        self.text(125,730,f"PIOCHE  {game.pioche.nb_cartes_restantes}",17)
        if self.hidden or self.busy:
            if not self.busy:
                self.targets["show"] = (410,600,1030,720)
                self.box(410,600,620,120,color)
                self.text(720,641,game.joueur_actif.prenom.upper()+"  ·  À VOUS DE JOUER",26)
                self.text(720,685,"Afficher mes cartes   [Espace]",19)
            return
        cards = game.joueur_actif.cartes
        self.text(660,532,game.joueur_actif.prenom.upper()+"   /   À VOUS DE JOUER",25,accent,"bold italic")
        for i,c in enumerate(cards):
            active = i in self.selected
            x = 660-len(cards)*76+i*152+9
            y = 588-(17 if active else 8 if self.hover==i else 0)
            self.targets[i]=(x,570,x+134,780)
            self.box(x,y,134,182,"#fcf8ee",color if active else "#bac7db",6 if active else 1)
            self.text(x+67,y+47,c.num,66,INK,"bold italic")
            self.foil(x+41,y+152,1,INK)
            if active:
                self.box(x,y,26,26,color)
                self.text(x+13,y+13,self.selected.index(i)+1,15)
        actions = game.actions(self.values())
        for i,key in enumerate(("avancer","reculer","attaquer")):
            y = 575+i*72
            enabled = key in actions
            if enabled:
                self.targets[key]=(1090,y,1392,y+57)
            hot = enabled and key==self.hover
            self.box(1090,y,302,57,color if hot else "#0a1830",accent if enabled else "#283856",2)
            self.text(1241,y+28,key.upper(),23,WHITE if enabled else "#7989a3","bold italic")
            if hot:
                dest = actions[key]
                self.box(48+56*dest,455,55,43,color,WHITE,2)
                self.text(76+56*dest,476,dest+1,21)
        hint = "Sélectionnez une carte" if not self.selected else "Choisissez une action" if actions else "Sélection incompatible"
        self.text(660,794,hint,15,MUTED,"normal")

    def draw(self, positions=None):
        w,h = self.winfo_width(),self.winfo_height()
        if min(w,h)<50:
            return
        self.scale = min(w/1440,h/810)
        self.dx,self.dy = (w-1440*self.scale)/2,(h-810*self.scale)/2
        self.delete("all")
        self.targets.clear()
        players = [self.game.joueur1,self.game.joueur2]
        self.stage(positions or [p.position_sur_le_plateau for p in players])
        self.box(0,0,1440,108,INK)
        self.header(players)
        self.hand(players.index(self.game.joueur_actif))

    def transition(self, before, callback):
        self.busy = True
        self.selected.clear()
        self.hover = None
        self.config(cursor="")
        end = [p.position_sur_le_plateau for p in (self.game.joueur1,self.game.joueur2)]
        def step(n):
            t = n/10
            t = t*t*(3-2*t)
            if end[0] == end[1]:
                self.lunge = 30 * (1-abs(n-6)/6) if n < 10 else 0
            self.draw([a+(b-a)*t for a,b in zip(before,end)])
            if n<10:
                self.after(16,step,n+1)
            else:
                callback()
                self.busy = False
                self.hidden = True
                self.draw()
        step(0)
