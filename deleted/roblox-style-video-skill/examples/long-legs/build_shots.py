"""Long Legs — 140 shots, one per word group, each showing what those words say (no repeated angles of one scene).
Line texts come from build/timing.json so the voice timing is unchanged."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(HERE, 'build', 'timing.json'), encoding='utf8')); TXT = [l['text'] for l in T['lines']]
base = json.load(open(os.path.join(HERE, 'build', 'story_74.json'), encoding='utf8'))
cast = dict(base['cast']); cast.update({'gov': {'preset': 'mayor'}, 'kidb': {'preset': 'girl'}, 'kidc': {'preset': 'kid', 'shirt': '#f783ac'}, 'worker': {'preset': 'worker'}})
S = []
def C(move, on='hero', shot='medium', **k): c = {'on': on, 'shot': shot, 'move': move}; c.update(k); return c
SPOT = {'city': [0.0, 1.9, 7.6], 'bedroom': [0.2, 1.4, 1.2], 'living_room': [1.5, 1.4, 2.4], 'classroom': [0.0, 1.6, 3.0], 'court': [0.0, 1.6, 6.0]}
def PHONE(set_, mood='day', speed=.9, tight=False, up=0, **p):
    px, py, pz = SPOT[set_]; sc = .5; cen = [px, py + 6.6 * sc / 2, pz + .1]  # phone centre
    prop = {'type': 'bigphone', 'at': [px, py, pz], 'scale': sc, 'speed': speed, 'glow': .45 if mood == 'night' else .8}; prop.update(p)
    return dict(set_=set_, mood=mood, props=[prop], camera={'on': cen, 'shot': 'extreme' if tight else 'close', 'move': 'ref-push-slow' if tight else 'ref-insert', 'look': [0, up, 0], 'focus': {'on': cen, 'strength': .8, 'depth': .7}, 'fit': False})
def sh(set_='city', mood='day', cast=None, camera=None, **k):
    d = {'set': set_, 'mood': mood}
    if cast: d['cast'] = cast
    if camera: d['camera'] = camera
    d.update(k); S.append(d)
def P(**k): sh(**PHONE(**k))
SW = [0, .3, 6.7]; WALK = {'walkers': 10}
H = 'hero'

# 0-4  the rule
sh(cast={H: {'at': [-1, .3, 6.7], 'legs': 3, 'do': [{'do': 'walk', 'at': 0, 'to': [3, .3, 6.7], 'until': 'end'}]}}, camera={'on': H, 'shot': 'full', 'angle': 'eye', 'move': [{'move': 'descend', 'amount': .2, 'ease': 'glide', 'keep': 1}]}, extras=WALK)
sh(cast={'a1': {'at': [-2, .3, 6.7], 'legs': 2, 'hold': 'phone', 'expr': 'happy', 'do': [{'do': 'show', 'at': 0, 'until': 'end'}]}}, camera=C('ref-push', 'a1', 'medium'))
P(set_='city', speed=1.6)
sh(cast={'a2': {'spot': 'sidewalk', 'legs': 6}}, camera=C('ref-tilt-up', [0, 2.5, 6.7], 'medium', angle='low'))
sh(cast={H: {'spot': 'sidewalk', 'do': [{'do': 'grow', 'to': 2.6, 'at': 0, 'until': 'end'}]}}, camera=C('ref-push-slow', [0, 4.2, 6.7], 'full'))
# 5-13  10 cm, no limit
P(set_='living_room', speed=1.0, tight=True, up=.5)
P(set_='living_room', speed=.4)
sh('living_room', cast={H: {'spot': 'center', 'hold': 'phone', 'expr': 'sus', 'do': [{'do': 'show', 'at': 0, 'until': 'end'}]}}, camera=C('ref-push', H, 'medium'))
sh('living_room', cast={H: {'spot': 'center', 'legs': 1, 'do': [{'do': 'grow', 'to': 1.25, 'at': 0, 'until': 'end'}]}}, camera=C('ref-push-slow', [1.5, 1.2, 1.5], 'medium', angle='low'))
sh('living_room', cast={H: {'spot': 'center', 'legs': 1.25, 'expr': 'surprised', 'do': [{'do': 'look', 'at': 0, 'down': .5, 'dur': .6, 'hold': True}]}}, camera=C('ref-push', H, 'full'))
sh('living_room', cast={H: {'spot': 'center', 'legs': 1.3, 'expr': 'proud'}}, camera=C('ref-push', H, 'full', angle='low'))
sh(cast={'a3': {'at': [-5, .3, 6.7], 'legs': 5}, 'a4': {'at': [0, .3, 6.7], 'legs': 9}, 'a5': {'at': [5, .3, 6.7], 'legs': 14}}, camera=C('ref-truck', ['a3', 'a4'], 'wide'), extras=WALK)
sh(cast={'a6': {'spot': 'sidewalk', 'legs': 18}}, camera=C('ref-elevate', 'a6', 'full', angle='low', amount=.3))
sh(cast={'a7': {'spot': 'center', 'legs': 35}}, camera=C('ref-flyover', 'a7', 'full', angle='high'))
# 14-19  the student
sh('classroom', cast={'student': {'spot': 'desk2', 'expr': 'smile'}, 's1': {'spot': 'desk1'}, 's3': {'spot': 'desk3'}, 's5': {'spot': 'desk5'}}, camera=C('ref-push', 'student', 'full', angle='high'))
sh('classroom', cast={'student': {'spot': 'desk2', 'hold': 'phone', 'expr': 'sus', 'do': [{'do': 'show', 'at': 0, 'until': 'end'}]}}, camera=C('ref-push-ramp', 'student', 'close'))
sh('classroom', cast={'teacher': {'spot': 'teacher', 'face': 'board', 'do': [{'do': 'talk', 'at': 0, 'until': 'end'}]}, 's1': {'spot': 'desk1'}, 's4': {'spot': 'desk4'}}, camera=C('ref-push', 'teacher', 'full'))
sh('classroom', cast={'student': {'spot': 'desk2', 'legs': 1.5, 'hold': 'phone', 'do': [{'do': 'grow', 'to': 2.6, 'at': 0, 'until': 'end'}]}}, camera=C('ref-push-slow', 'student', 'wide', angle='high'))
sh('classroom', cast={'student': {'spot': 'desk2', 'legs': 3.4, 'expr': 'nervous'}}, camera=C('ref-creep', 'student', 'full', angle='low'))
sh('classroom', cast={'student': {'spot': 'desk2', 'legs': 3.6, 'expr': 'shock'}}, camera=C('ref-push', 'student', 'medium', angle='high'))
# 20-24  the man
sh('bedroom', 'night', cast={'man': {'spot': 'bed', 'hold': 'phone', 'expr': 'happy'}}, camera=C('ref-push', 'man', 'medium', angle='top'))
sh('bedroom', 'night', cast={'man': {'spot': 'bed', 'hold': 'phone', 'expr': 'sleepy'}}, camera=C('ref-topdown', 'man', 'full', angle='top'))
sh('city', 'night', cast={'man': {'at': [-3.2, 2.9, -14.5], 'base': 'lie', 'face': 0, 'legs': 4.5, 'expr': 'asleep'}}, camera=C('ref-push', [-3.2, 2.6, -9.6], 'close', **{'from': 'front-left'}))
sh('city', 'night', cast={'man': {'at': [-3.2, 2.9, -14.5], 'base': 'lie', 'face': 0, 'legs': 4.5, 'expr': 'asleep'}}, camera=C('ref-push-slow', [-3.2, 3.4, -9], 'wide', angle='eye', **{'from': 'front-left'}))
sh('city', 'night', cast={'man': {'at': [-3.2, 2.9, -14.5], 'base': 'lie', 'face': 0, 'legs': 4.5, 'expr': 'asleep'}}, camera=C('ref-insert', [-3.2, 3.0, -10.5], 'medium', angle='high', **{'from': 'front-left'}))
# 25-34  basketball
sh('court', cast={'baller': {'spot': 'hoop2', 'legs': 2.5}, 'baller2': {'spot': 'center'}}, camera=C('ref-flyover', ['baller', 'baller2'], 'wide', angle='high'))
sh('court', cast={'baller': {'at': [-1.5, 0, 8.6], 'legs': 2.5, 'hold': 'phone', 'expr': 'happy', 'do': [{'do': 'show', 'at': 0, 'until': 'end'}]}, 'baller2': {'at': [1.5, 0, 8.6], 'hold': 'phone', 'expr': 'happy', 'do': [{'do': 'show', 'at': 0, 'until': 'end'}]}}, camera=C('ref-push', ['baller', 'baller2'], 'full'))
sh('court', cast={'baller': {'at': [-1.5, 0, 6], 'legs': 3.2, 'expr': 'smirk'}, 'baller2': {'at': [2, 0, 6], 'expr': 'sad'}}, camera=C('ref-push', ['baller', 'baller2'], 'full', angle='low'))
sh('court', 'sunset', cast={'baller': {'spot': 'bench', 'legs': 2.5, 'hold': 'phone', 'expr': 'sleepy', 'do': [{'do': 'show', 'at': 0, 'until': 'end'}]}}, camera=C('ref-push-slow', 'baller', 'full', **{'from': 'front-left'}))
P(set_='court', mood='sunset', speed=1.3)
sh('court', cast={'baller': {'spot': 'hoop', 'legs': 4}, 'baller2': {'spot': 'center', 'do': [{'do': 'run', 'at': 0, 'to': [4, 0, 1], 'until': 'end'}]}, 'p3': {'at': [-4, 0, 3]}}, camera=C('ref-elevate', ['baller', 'baller2'], 'wide', angle='high', amount=.3))
sh('court', cast={'baller': {'spot': 'hoop', 'legs': 5, 'expr': 'cool'}}, camera=C('ref-push', 'baller', 'full'))
sh('court', cast={'baller': {'spot': 'hoop', 'legs': 5, 'expr': 'cool'}}, camera=C('ref-tilt-up', [-12, 3, 0], 'full', angle='low'))
sh('court', cast={'baller': {'spot': 'hoop', 'legs': 5, 'expr': 'smirk'}}, camera=C('ref-push-ramp', 'baller', 'close'))
sh('court', cast={'baller': {'spot': 'hoop', 'legs': 5, 'expr': 'smirk', 'do': [{'do': 'point', 'dir': 'up', 'at': 0, 'dur': .8}]}, 'baller2': {'at': [-9, 0, 2], 'face': 'hoop', 'do': [{'do': 'jump', 'at': .1, 'dur': .6}]}}, camera=C('ref-push', ['baller', 'baller2'], 'wide'))
# 35-44  the giant
sh(cast={'giant': {'spot': 'center', 'legs': 30}}, camera=C('ref-flight-rise', 'giant', 'full', angle='eye'), extras=WALK)
sh(cast={'giant': {'spot': 'center', 'legs': 60}}, camera=C('ref-flyover', [0, 10, 1.5], 'establishing', angle='high'))
sh(cast={'giant': {'spot': 'center', 'legs': 60}}, camera=C('ref-push', [0, 2.5, 1.5], 'medium', angle='low'), extras=WALK)
sh(cast={'giant': {'spot': 'center', 'legs': 60}}, camera=C('ref-tilt-up', [0, 12, 1.5], 'wide', angle='low'))
sh(cast={'giant': {'spot': 'center', 'legs': 60, 'expr': 'happy'}}, camera=C('ref-push', 'giant', 'medium', angle='eye'))
sh(cast={'gov': {'spot': 'sidewalk', 'expr': 'proud', 'do': [{'do': 'talk', 'at': 0, 'until': 'end'}]}}, camera=C('ref-push', 'gov', 'medium'))
sh(props=[{'type': 'router', 'at': [0, 1.3, 7.8], 'scale': .9}], cast={'worker': {'at': [1.6, .3, 7.2], 'expr': 'happy', 'face': -30}}, camera={'on': [0, 2.0, 7.8], 'shot': 'close', 'move': 'ref-insert', 'focus': {'on': [0, 2, 7.8], 'strength': .7}, 'fit': False})
sh(cast={'giant': {'spot': 'center', 'legs': 60, 'expr': 'happy'}}, camera=C('ref-push-ramp', 'giant', 'close', angle='low'))
sh(cast={'giant': {'spot': 'center', 'legs': 60, 'hold': 'phone', 'expr': 'happy', 'do': [{'do': 'show', 'at': 0, 'until': 'end'}]}}, camera=C('ref-push', 'giant', 'medium', **{'from': 'front-left'}))
sh(props=[{'type': 'bigphone', 'at': [0, 120, 2.2], 'scale': .5, 'speed': 1.2, 'glow': .8}], cast={'giant': {'spot': 'center', 'legs': 60}}, camera={'on': [0, 121.65, 2.3], 'shot': 'close', 'move': 'ref-insert', 'focus': {'on': [0, 121.65, 2.3], 'strength': .7}, 'fit': False})
# 45-53  the narrator, last night
sh('living_room', cast={H: {'spot': 'sofa', 'expr': 'cool'}}, camera=C('ref-push', H, 'medium', yaw=90, **{'from': 'front'}))
sh('living_room', cast={H: {'spot': 'sofa', 'expr': 'smirk', 'do': [{'do': 'headshake', 'at': 0, 'dur': .9}]}}, props=[{'type': 'phone', 'at': [-3.4, 1.42, -.2], 'yaw': 90}], camera=C('ref-push-ramp', H, 'close', yaw=90, **{'from': 'front'}))
sh('city', 'night', camera=C('ref-push', [-5, 3, -10], 'wide', angle='eye'))
sh('bedroom', 'night', cast={H: {'spot': 'bed', 'expr': 'sus', 'hold': 'phone'}}, camera=C('ref-topdown', H, 'full', angle='top'))
sh('bedroom', 'night', cast={H: {'spot': 'bed', 'expr': 'sus', 'do': [{'do': 'think', 'at': 0, 'until': 'end'}]}}, camera=C('ref-push', H, 'close', angle='top'))
P(set_='bedroom', mood='night', speed=.8)
P(set_='bedroom', mood='night', speed=1.4, tight=True, up=.5)
sh('bedroom', 'night', cast={H: {'spot': 'bed', 'expr': 'happy', 'hold': 'phone'}}, camera=C('ref-push', H, 'medium', angle='top'))
P(set_='bedroom', mood='night', speed=2.2, tight=True, up=-.5)
# 54-58  you
sh('city', 'night', camera=C('ref-flyover', [0, 3, -10], 'establishing', angle='high'))
sh('bedroom', 'night', cast={'kidb': {'spot': 'bed', 'hold': 'phone', 'expr': 'happy'}}, camera=C('ref-topdown', 'kidb', 'full', angle='top'))
P(set_='living_room', mood='night', speed=1.0)
sh('bedroom', 'night', cast={H: {'spot': 'bed', 'expr': 'sus', 'hold': 'phone'}}, camera=C('ref-push-ramp', H, 'close', angle='top'))
sh('bedroom', 'night', cast={'kidc': {'spot': 'bed', 'hold': 'phone', 'expr': 'sus'}}, camera=C('ref-push', 'kidc', 'medium', angle='top'))
# 59-63  three hours later
sh('bedroom', 'night', props=[{'type': 'alarm', 'at': [1.2, 1.5, -1.4]}], camera={'on': [1.2, 2.0, -1.4], 'shot': 'close', 'move': 'ref-insert', 'focus': {'on': [1.2, 2, -1.4], 'strength': .7}, 'fit': False})
sh('bedroom', 'night', cast={H: {'spot': 'bed', 'expr': 'sleepy', 'hold': 'phone'}}, camera=C('ref-push-slow', H, 'close', angle='top'))
sh('bedroom', 'night', props=[{'type': 'phone', 'at': [-.2, 1.65, -.5]}], cast={H: {'spot': 'bed', 'expr': 'asleep'}}, camera={'on': [-.2, 1.8, -.5], 'shot': 'close', 'move': 'ref-insert', 'angle': 'high', 'focus': {'on': [-.2, 1.8, -.5], 'strength': .7}, 'fit': False})
sh('bedroom', 'day', cast={H: {'spot': 'bed', 'expr': 'sleepy', 'legs': 1.2}}, camera=C('ref-push', H, 'medium', angle='high'))
sh('bedroom', 'day', cast={H: {'spot': 'bed', 'expr': 'surprised', 'legs': 1.4}}, camera=C('ref-push', H, 'full', angle='high'))
# 64-69  twelve meters
sh(cast={H: {'at': [-5.5, .3, -10.9], 'base': 'lie', 'legs': 17, 'face': 'front'}}, camera=C('ref-push', [-5.5, 1.5, 6], 'medium', angle='low'))
sh(cast={H: {'at': [-5.5, .3, -10.9], 'base': 'lie', 'legs': 17, 'face': 'front'}}, camera=C('ref-flyover', [-5.5, 2, 4], 'wide', angle='high'))
sh(cast={H: {'at': [-5.5, .3, -10.9], 'base': 'lie', 'legs': 17, 'face': 'front'}}, camera=C('ref-elevate', [-5.5, 2, 2], 'establishing', angle='high', amount=.4))
sh(cast={H: {'at': [-5.5, .3, -9], 'legs': 9, 'face': 'front', 'expr': 'nervous'}}, camera=C('ref-push', H, 'full', angle='low'))
sh(cast={H: {'at': [-5.5, .3, -9], 'legs': 9, 'face': 'front', 'expr': 'nervous'}}, camera=C('ref-push', [-6, 3, -11], 'medium'))
sh(cast={H: {'at': [-5.5, .3, -9], 'legs': 9, 'face': 'front', 'expr': 'sad'}}, camera=C('ref-push-slow', H, 'wide', **{'from': 'front-left'}))
# 70-73  mom
sh(cast={'mom': {'at': [-5.5, .3, -10.3], 'face': 'front', 'expr': 'angry'}}, camera=C('ref-push', 'mom', 'full'))
sh(cast={'mom': {'at': [-5.5, .3, -10.3], 'face': 'front', 'expr': 'furious', 'do': [{'do': 'talk', 'at': 0, 'until': 'end'}]}}, camera=C('ref-push', 'mom', 'medium'))
sh(cast={'mom': {'at': [-5.5, .3, -10.3], 'face': 'front', 'expr': 'furious', 'do': [{'do': 'point', 'dir': 'up', 'at': 0, 'until': 'end'}]}}, camera=C('ref-push-ramp', 'mom', 'close'))
sh(cast={H: {'at': [-5.5, .3, -9], 'legs': 9, 'face': 'front', 'expr': 'cringe'}}, camera=C('ref-push', H, 'close'))
# 74-79  six steps
sh(cast={H: {'at': [-14, .3, 6.7], 'legs': 9, 'expr': 'happy', 'do': [{'do': 'walk', 'at': 0, 'to': [-8, .3, 6.7], 'until': 'end'}]}}, props=[{'type': 'bus', 'at': [-4, 0, 2.6], 'yaw': 0}], camera=C('ref-push-slow', [-11, 8, 6.7], 'wide'))
sh(cast={H: {'at': [-8, .3, 6.7], 'legs': 9, 'expr': 'happy', 'do': [{'do': 'walk', 'at': 0, 'to': [-2, .3, 6.7], 'until': 'end'}]}}, props=[{'type': 'bus', 'at': [-4, 0, 2.6], 'yaw': 0}], camera=C('ref-push-slow', [-4, 8, 6.7], 'wide', angle='low'))
sh(cast={H: {'at': [-2, .3, 6.7], 'legs': 9, 'expr': 'cool', 'do': [{'do': 'walk', 'at': 0, 'to': [2, .3, 6.7], 'until': 'end'}]}}, camera=C('ref-push-slow', [0, 16, 6.7], 'medium'))
sh(cast={H: {'at': [0, .3, 6.7], 'legs': 9, 'do': [{'do': 'walk', 'at': 0, 'to': [3, .3, 6.7], 'until': 'end'}]}}, camera=C('ref-push-slow', [1.5, 1.2, 6.7], 'medium', angle='low'))
sh(cast={H: {'at': [3, .3, 6.7], 'legs': 9, 'do': [{'do': 'walk', 'at': 0, 'to': [6, .3, 6.7], 'until': 'end'}]}}, camera=C('ref-push-slow', [4.5, 4, 6.7], 'wide', angle='top'))
sh(cast={H: {'at': [6, .3, 6.7], 'legs': 9, 'do': [{'do': 'walk', 'at': 0, 'to': [16, .3, 6.7], 'until': 'end'}]}}, camera=C('ref-push-slow', [11, 9, 6.7], 'establishing', angle='high'))
# 80-82  classroom
sh('classroom', cast={H: {'spot': 'desk3', 'legs': 6, 'expr': 'nervous'}, 's1': {'spot': 'desk1'}, 's2': {'spot': 'desk2'}}, camera=C('ref-push', H, 'wide', angle='high'))
sh('classroom', cast={'s1': {'spot': 'desk1', 'expr': 'shock'}, 's2': {'spot': 'desk2', 'expr': 'surprised'}, 's4': {'spot': 'desk4', 'expr': 'shock'}}, camera=C('ref-push', ['s1', 's2'], 'full'))
sh('classroom', cast={H: {'spot': 'desk3', 'legs': 6, 'expr': 'cringe'}}, camera=C('ref-push-ramp', H, 'close'))
# 83-90  the discovery
sh(cast={H: {'spot': 'sidewalk', 'legs': 6, 'expr': 'sus', 'do': [{'do': 'think', 'at': 0, 'until': 'end'}]}}, camera=C('ref-push', H, 'full'), extras=WALK)
P(set_='city', speed=.7)
sh(cast={H: {'spot': 'sidewalk', 'legs': 6, 'hold': 'phone', 'expr': 'surprised'}}, camera=C('ref-push-ramp', H, 'close'))
sh(cast={H: {'spot': 'sidewalk', 'legs': 6, 'hold': 'phone', 'expr': 'happy'}}, camera=C('ref-push', H, 'medium', angle='low'))
P(set_='city', speed=.8, tight=True, up=.5)
P(set_='city', speed=-.9)
sh(cast={H: {'spot': 'sidewalk', 'legs': 6, 'do': [{'do': 'shrink', 'to': 5, 'at': 0, 'until': 'end'}]}}, camera=C('ref-push-slow', [0, 3, 6.7], 'medium', angle='low'))
sh(cast={H: {'spot': 'sidewalk', 'legs': 5, 'do': [{'do': 'shrink', 'to': 4, 'at': 0, 'until': 'end'}]}}, camera=C('ref-push-slow', [0, 5, 6.7], 'wide'))
# 91-95  scrolling backward
sh(cast={H: {'spot': 'sidewalk', 'legs': 4, 'hold': 'phone', 'expr': 'cool'}}, camera=C('ref-push-ramp', H, 'close'))
P(set_='city', speed=-1.2)
P(set_='city', speed=-1.8, tight=True, up=-.5)
sh(cast={H: {'spot': 'sidewalk', 'legs': 4, 'do': [{'do': 'shrink', 'to': 3, 'at': 0, 'until': 'end'}]}}, props=[{'type': 'bus', 'at': [-6, 0, 2.6], 'yaw': 0}], camera=C('ref-push-slow', [0, 3, 6.7], 'wide', angle='low'))
sh(cast={H: {'spot': 'sidewalk', 'legs': 3, 'expr': 'happy', 'do': [{'do': 'shrink', 'to': 1.6, 'at': 0, 'until': 'end'}]}}, camera=C('ref-push-slow', [0, 4.5, 6.7], 'full'))
# 96-103  the phone freezes
sh(cast={H: {'spot': 'sidewalk', 'legs': 1.6, 'hold': 'phone', 'expr': 'shock'}}, camera=C('ref-push-ramp', H, 'close'))
P(set_='city', speed=-1.0, freeze=0.0)
P(set_='city', speed=-2.0, tight=True, up=.5)
P(set_='city', speed=-3.0)
sh(cast={H: {'spot': 'sidewalk', 'legs': 1.5, 'hold': 'phone', 'expr': 'scared', 'do': [{'do': 'shrink', 'to': 1.2, 'at': 0, 'until': 'end'}]}}, camera=C('ref-push', H, 'medium'))
sh(cast={H: {'spot': 'sidewalk', 'legs': 1.2, 'expr': 'scared', 'do': [{'do': 'scared', 'at': 0, 'until': 'end'}, {'do': 'shrink', 'to': .8, 'at': 0, 'until': 'end'}]}}, camera=C('ref-shake-push', H, 'close'))
sh(cast={H: {'spot': 'sidewalk', 'legs': .8, 'expr': 'shock', 'do': [{'do': 'panic', 'at': 0, 'until': 'end'}, {'do': 'shrink', 'to': .4, 'at': 0, 'until': 'end'}]}}, camera=C('ref-shake-push', H, 'full', **{'from': 'front-left'}))
sh(cast={H: {'spot': 'sidewalk', 'legs': .4, 'expr': 'scared', 'do': [{'do': 'shrink', 'to': .08, 'at': 0, 'until': 'end'}]}}, camera=C('ref-shake-push', H, 'full', angle='high'))
# 104-108  2 cm
sh(cast={H: {'spot': 'sidewalk', 'legs': .08, 'hold': 'phone', 'expr': 'nervous'}}, camera=C('ref-push', H, 'medium', angle='high'))
P(set_='city', speed=-2.0, off=0.0)
sh(cast={H: {'spot': 'sidewalk', 'legs': .03, 'expr': 'blank'}}, camera=C('ref-push', H, 'full'), extras=WALK)
sh(cast={H: {'spot': 'sidewalk', 'legs': .03, 'expr': 'blank'}}, camera=C('ref-push-slow', [0, .5, 6.7], 'close', angle='low'))
sh(cast={H: {'spot': 'sidewalk', 'legs': .03, 'expr': 'blank'}}, camera=C('ref-push-ramp', H, 'close'))
# 109-111  backpack
sh(cast={'bro': {'spot': 'sidewalk', 'expr': 'happy'}}, camera=C('ref-push', 'bro', 'medium'))
sh(cast={'bro': {'at': [-4, .3, 6.7], 'face': 'right', 'do': [{'do': 'walk', 'at': 0, 'to': [-1, .3, 6.7], 'until': 'end'}]}, H: {'at': [-5.15, 3.3, 6.7], 'size': .42, 'legs': .03, 'expr': 'blank', 'face': 'right', 'do': [{'do': 'walk', 'at': 0, 'to': [-2.15, 3.3, 6.7], 'until': 'end'}]}}, camera=C('ref-push', 'bro', 'medium', **{'from': 'behind-left'}))
sh(cast={'bro': {'at': [-1, .3, 6.7], 'face': 'right', 'do': [{'do': 'walk', 'at': 0, 'to': [5, .3, 6.7], 'until': 'end'}]}, H: {'at': [-2.15, 3.3, 6.7], 'size': .42, 'legs': .03, 'expr': 'blank', 'face': 'right', 'do': [{'do': 'walk', 'at': 0, 'to': [3.85, 3.3, 6.7], 'until': 'end'}]}}, camera=C('ref-truck', 'bro', 'wide', **{'from': 'behind'}))
# 112-125  control
sh('living_room', cast={H: {'spot': 'center', 'expr': 'sus'}}, camera=C('ref-push', H, 'medium'))
sh('living_room', cast={H: {'spot': 'center', 'expr': 'smirk'}}, camera=C('ref-push-ramp', H, 'close'))
P(set_='living_room', speed=1.0)
sh('living_room', cast={H: {'spot': 'center', 'expr': 'happy', 'do': [{'do': 'grow', 'to': 1.8, 'at': 0, 'until': 'end'}]}}, camera=C('ref-push-slow', [1.5, 3.2, 1.5], 'full'))
sh('living_room', cast={H: {'spot': 'center', 'legs': 1.8, 'expr': 'happy', 'do': [{'do': 'shrink', 'to': .6, 'at': 0, 'until': 'end'}]}}, camera=C('ref-push-slow', [1.5, 2.6, 1.5], 'full'))
sh('living_room', camera=C('ref-tilt-up', [-7.4, 4.4, 2.2], 'medium', angle='low', **{'from': 'front-right'}))
sh('living_room', cast={H: {'at': [-5.2, 0, 3.8], 'face': 'front', 'expr': 'sus', 'do': [{'do': 'point', 'dir': 'up', 'at': 0, 'until': 'end'}]}}, camera=C('ref-push', H, 'full', angle='low'))
sh('living_room', cast={H: {'at': [-5.2, 0, 3.8], 'face': 'front', 'expr': 'happy', 'do': [{'do': 'grow', 'to': 1.7, 'at': 0, 'dur': .45}]}}, camera=C('ref-push-slow', [-5.2, 3.5, 3.8], 'full'))
sh(cast={H: {'at': [6, .3, 6.7], 'expr': 'sus', 'do': [{'do': 'look', 'at': 0, 'down': -.6, 'dur': .5, 'hold': True}]}}, camera=C('ref-push', H, 'medium', angle='low'))
sh(camera=C('ref-tilt-up', [0, 20, -26], 'wide', angle='low'))
sh(cast={H: {'spot': 'sidewalk', 'expr': 'cool', 'do': [{'do': 'grow', 'to': 40, 'at': 0, 'until': 'end'}]}}, camera=C('ref-push-slow', [0, 26, 6.7], 'establishing', angle='low'))
sh(cast={H: {'spot': 'sidewalk', 'expr': 'proud'}}, camera=C('ref-push-ramp', H, 'close'))
sh(cast={H: {'spot': 'sidewalk', 'expr': 'happy', 'hold': 'phone', 'do': [{'do': 'show', 'at': 0, 'until': 'end'}]}}, camera=C('ref-push', H, 'medium'))
sh(cast={H: {'spot': 'sidewalk', 'expr': 'cool', 'legs': 1, 'do': [{'do': 'grow', 'to': 1.4, 'at': 0, 'dur': .35}, {'do': 'shrink', 'to': 1, 'at': .4, 'dur': .35}]}}, camera=C('ref-push-slow', [0, 3.6, 6.7], 'full'))
# 126-132  you
sh('living_room', cast={H: {'spot': 'center', 'expr': 'sus'}}, camera=C('ref-push', H, 'medium'))
sh('living_room', cast={H: {'spot': 'center', 'expr': 'sus', 'do': [{'do': 'think', 'at': 0, 'until': 'end'}]}}, camera=C('ref-push-ramp', H, 'close'))
P(set_='living_room', speed=1.2)
P(set_='living_room', speed=1.6, tight=True, up=.5)
sh(cast={'a8': {'spot': 'sidewalk', 'legs': 7}}, camera=C('ref-push', 'a8', 'full', angle='low'))
sh(cast={'a9': {'spot': 'sidewalk', 'legs': 45}}, camera=C('ref-elevate', 'a9', 'full', angle='low', amount=.3))
sh(cast={'a10': {'spot': 'center', 'legs': 120}}, camera=C('ref-tilt-up', [0, 3, 1.5], 'wide', angle='low'))
# 133-139  your world
sh(camera={'on': [0, 3, 1.5], 'shot': 'establishing', 'angle': 'high', 'move': 'ref-flyover'}, extras=WALK)
sh(cast={'b1': {'at': [-6, .3, 6.7], 'legs': 4}, 'b2': {'at': [-1, .3, 6.7], 'legs': 7}, 'b3': {'at': [4, .3, 6.7], 'legs': 2.5}}, camera=C('ref-truck', ['b1', 'b2', 'b3'], 'wide'), extras=WALK)
sh(cast={H: {'spot': 'sidewalk', 'expr': 'smile'}}, camera={'on': H, 'shot': 'establishing', 'angle': 'high', 'move': 'ref-push-slow'}, extras=WALK)
sh('living_room', cast={H: {'spot': 'center', 'expr': 'sus'}}, camera=C('ref-push', H, 'close'))
sh('living_room', cast={H: {'spot': 'center', 'expr': 'nervous', 'do': [{'do': 'look', 'at': .05, 'down': .6, 'dur': .6, 'hold': True}]}}, camera=C('ref-push-ramp', H, 'close'))
sh('living_room', cast={H: {'spot': 'center', 'expr': 'shock'}}, camera=C('ref-push-slow', [1.5, 1.2, 1.5], 'medium', angle='top'))
sh('living_room', cast={H: {'spot': 'center', 'expr': 'shock', 'do': [{'do': 'grow', 'to': 2.2, 'at': 0, 'until': 'end'}]}}, camera=C('ref-push-slow', [1.5, 3.5, 1.5], 'full', angle='top'))

assert len(S) == len(TXT), (len(S), len(TXT))
for d, t in zip(S, TXT): d['lines'] = [t]
story = {'title': 'Long Legs', 'logline': base['logline'], 'fps': 30, 'style': base['style'], 'cast': cast, 'shots': S}
json.dump(story, open(os.path.join(HERE, 'story.json'), 'w', encoding='utf8'), indent=1, ensure_ascii=False)
print(len(S), 'shots')
