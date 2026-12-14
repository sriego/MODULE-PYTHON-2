def healing_potion() -> str:
    from .elements import create_fire, create_water

    return f"Healing potion brewed with {create_fire()} and {create_water()}"


def strength_potion() -> str:
    from .elements import create_fire, create_earth

    return f"Strength potion brewed with {create_earth()} and {create_fire()}"


def invisibility_potion() -> str:
    from .elements import create_water, create_air

    return f"Invisibility potion brewed with {create_air()} and "\
        f"{create_water()}"


def wisdom_potion() -> str:
    from .elements import create_fire, create_water, create_earth, create_air

    return f"Wisdompotion brewed with all elements: {create_fire()}, "\
        f"{create_water()}, {create_earth()}, {create_air()}"
