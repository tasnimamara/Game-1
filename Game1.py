from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController

app = Ursina()

window.exit_button.visible = False
window.fps_counter_enabled = False

class level_1_class(Entity):
    def __init__(self, **kwargs):
        super().__init__()
        self.player = FirstPersonController(y=2, speed=5) #create player
        #self.wall = Entity(model='cube', scale=(1,5,20), position=(5,2.5,0), color=color.red, collider='box') #create wall
        self.blocks = [] #list to hold blocks
        self.player.position.z = 10 #set player starting position
        window.fullscreen = True
        self.environment()  # Call environment here
    
    def environment(self):
        Sky(texture='sky_default') #add sky
        self.ground = Entity(model='plane', scale=Vec3(100,1,100), texture='grass', texture_scale=(10,10), collider='mesh') #create ground

        self.castle = Entity(
            parent=scene,
            scale=1,
            position=Vec3(0, 0, 0),
            rotation=Vec3(180, 180, 0),
            model='castle/source/DonanCastle.fbx',
            texture='castle/textures/DonanCastle_u1_v1_diffuse.jpeg',
            collider='box')

def windowChoice(choice):
    if choice == "level_1":
        level1 = level_1_class()

windowChoice("level_1") 
app.run()