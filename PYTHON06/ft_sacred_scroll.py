#!/usr/bin/env python3
import alchemy
import alchemy.elements

if __name__ == "__main__":
    print("=== Sacred Scroll Mastery ===\n")

    print("Testing direct module access:")
    try:
        print("alchemy.elements.create_fire(): " +
              alchemy.elements.create_fire())
    except AttributeError:
        print("alchemy.elements.create_fire(): AttributeError - not exposed")
    try:
        print("alchemy.elements.create_water(): " +
              alchemy.elements.create_water())
    except AttributeError:
        print("alchemy.elements.create_water(): AttributeError - not exposed")
    try:
        print("alchemy.elements.create_earth(): " +
              alchemy.elements.create_earth())
    except AttributeError:
        print("alchemy.elements.create_earth(): AttributeError - not exposed")
    try:
        print("alchemy.elements.create_air(): " +
              alchemy.elements.create_air())
    except AttributeError:
        print("alchemy.elements.create_air(): AttributeError - not exposed")

    print("\nTesting package-level access (controlled by __init__.py):")
    try:
        print("alchemy.create_fire(): " + alchemy.create_fire())
    except AttributeError:
        print("alchemy.create_fire(): " + "AttributeError - not exposed")
    try:
        print("alchemy.create_water(): " + alchemy.create_water())
    except AttributeError:
        print("alchemy.create_water(): " + "AttributeError - not exposed")
    try:
        print("alchemy.create_earth(): " + alchemy.create_earth())
    except AttributeError:
        print("alchemy.create_earth(): " + "AttributeError - not exposed")
    try:
        print("alchemy.create_air(): " + alchemy.create_air())
    except AttributeError:
        print("alchemy.create_air(): " + "AttributeError - not exposed")

    print("\nPackage metadata:")
    print("Version: " + alchemy.__version__)
    print("Author: " + alchemy.__author__)
