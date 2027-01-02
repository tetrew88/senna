"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.shortcutLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutLockedError
    target = ShortcutTarget()
    mothers = (ShortcutStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "shortcutStateError",
        "event": "shortcut locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of shortcut locked error",
        "classDescription": "class contained all basic information/functinality of a shortcut locked error"
    }
