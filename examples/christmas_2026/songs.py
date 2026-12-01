import cptkip.config.configuration as config

SONGS = [
    {
        "melody": '''C4:1 D:1 E:1 F:1 G:1 A:1 B:1 C5:1
                     B4:1 A:1 G:1 F:1 E:1 D:1 C:1''',
        "enabled": True,
        "tempo": 240,
    },
    {
        "melody": config.JINGLE_BELLS,
        "enabled": True,
        "tempo": 480,
    },
    {
        "melody": config.RUDOLPH,
        "enabled": True,
        "tempo": 480,
    },
    {
        "melody": config.SANTA_GOT_STUCK,
        "enabled": True,
        "tempo": 480,
    },
    {
        "melody": config.MERRY_CHRISTMAS,
        "enabled": True,
        "tempo": 480,
    },
]
