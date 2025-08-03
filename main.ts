basic.forever(function () {
    led.plot(randint(0, 4), randint(0, 4))
    music.play(music.tonePlayable(349, music.beat(BeatFraction.Whole)), music.PlaybackMode.InBackground)
    basic.pause(100)
    led.unplot(randint(0, 4), randint(0, 4))
    music.play(music.tonePlayable(262, music.beat(BeatFraction.Whole)), music.PlaybackMode.InBackground)
    basic.pause(100)
})
