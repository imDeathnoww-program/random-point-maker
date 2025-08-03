def on_forever():
    led.plot(randint(0, 4), randint(0, 4))
    music.play(music.tone_playable(349, music.beat(BeatFraction.WHOLE)),
        music.PlaybackMode.IN_BACKGROUND)
    basic.pause(100)
    led.unplot(randint(0, 4), randint(0, 4))
    music.play(music.tone_playable(262, music.beat(BeatFraction.WHOLE)),
        music.PlaybackMode.IN_BACKGROUND)
    basic.pause(100)
basic.forever(on_forever)
