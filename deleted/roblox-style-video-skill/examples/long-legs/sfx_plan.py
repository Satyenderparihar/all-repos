"""Adds story-specific sound effects to story.json (by shot index, checked against the shot's words).
Automatic sounds (stretch/shrink, giant steps, phone swipes, jump) come from the engine; these are the extra beats.
Run again after rebuilding the story: python sfx_plan.py"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(HERE, 'story.json')
# index: (expected words, [(sound, at seconds, gain), ...])
PLAN = {
    0: ('In this town,', [('whoosh_long', 0, .6)]),
    12: ('no', [('pop', 0, .5)]),
    13: ('limit.', [('riser', 0, .6)]),
    19: ('the ceiling.', [('thud', .1, .8)]),
    22: ('that his feet', [('whoosh', 0, .4)]),
    25: ('Even basketball', [('whoosh', 0, .5)]),
    30: ('every game.', [('ding', .05, .6)]),
    35: ('The biggest doomscroller', [('whoosh_long', 0, .7)]),
    39: ('skyscraper.', [('riser', 0, .7)]),
    41: ('a Wi Fi router', [('ding', .05, .7)]),
    42: ('on his head', [('pop', 0, .6)]),
    47: ('but last night', [('night_hit', 0, .6)]),
    59: ('Three hours', [('tick', 0, .6), ('tick', .25, .6)]),
    61: ('put my phone down,', [('thud', .15, .4)]),
    62: ('but when I tried to', [('day_chime', 0, .6)]),
    64: ('my legs', [('impact', 0, .7)]),
    66: ('long.', [('whoosh', 0, .5)]),
    70: ('My mom opened the window', [('pop_small', .1, .5)]),
    71: ('and shouted,', [('alert', 0, .6)]),
    73: ('go to sleep.', [('boop', .1, .5)]),
    82: ('was impossible.', [('thud', .1, .5)]),
    85: ('And then I discovered', [('sparkle', .1, .7)]),
    86: ('something incredible.', [('ding', .05, .6)]),
    96: ('but suddenly,', [('alert', 0, .6)]),
    97: ('my phone froze.', [('glitch', 0, .8)]),
    101: ('Stop,', [('impact', 0, .5)]),
    102: ('stop,', [('impact', 0, .55)]),
    103: ('stop.', [('impact', 0, .6)]),
    105: ('turned it off,', [('boop', .05, .7)]),
    107: ('two centimeters', [('pop_small', .05, .6)]),
    108: ('long.', [('poof', 0, .4)]),
    110: ('had to carry me', [('pop', .05, .5)]),
    113: ('something.', [('ding', 0, .5)]),
    119: ('One swipe.', [('swipe', 0, .6)]),
    122: ('One hundred swipes.', [('riser', 0, .6)]),
    125: ('control my height.', [('sparkle', .1, .5)]),
    131: ('One hundred meters?', [('whoosh', 0, .5)]),
    132: ('Maybe even a kilometer?', [('riser', 0, .7)]),
    133: ('Imagine if this', [('whoosh_long', 0, .5)]),
    137: ("don't look down.", [('boop', .1, .5)]),
    139: ('already be growing.', [('riser', 0, .7)]),
}
s = json.load(open(P, encoding='utf8')); sh = s['shots']; n = 0
for i, (words, sounds) in PLAN.items():
    assert sh[i]['lines'][0] == words, (i, sh[i]['lines'][0], words)
    fx = [f for f in sh[i].get('fx', []) if not (set(f) <= {'sfx', 'at', 'gain'})]  # replace earlier plain sounds
    fx += [{'sfx': nm, 'at': at, 'gain': g} for nm, at, g in sounds]; sh[i]['fx'] = fx; n += len(sounds)
json.dump(s, open(P, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
print('placed', n, 'story sounds on', len(PLAN), 'shots')
