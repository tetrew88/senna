"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.shortcutActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutActiveError
    target = ShortcutTarget()
    mothers = (ShortcutStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "shortcutStateError",
        "event": "shortcut active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of shortcut active error",
        "classDescription": "class contained all basic information/functinality of a shortcut active error"
    }
