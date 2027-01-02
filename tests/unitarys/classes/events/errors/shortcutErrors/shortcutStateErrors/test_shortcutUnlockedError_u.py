"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.shortcutUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutUnlockedError
    target = ShortcutTarget()
    mothers = (ShortcutStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "shortcutStateError",
        "event": "shortcut unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of shortcut unlocked error",
        "classDescription": "class contained all basic information/functinality of a shortcut unlocked error"
    }
