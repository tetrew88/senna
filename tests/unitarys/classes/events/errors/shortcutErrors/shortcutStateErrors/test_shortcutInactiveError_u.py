"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.shortcutInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutInactiveError
    target = ShortcutTarget()
    mothers = (ShortcutStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "shortcutStateError",
        "event": "shortcut inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of shortcut inactive error",
        "classDescription": "class contained all basic information/functinality of a shortcut inactive error"
    }
