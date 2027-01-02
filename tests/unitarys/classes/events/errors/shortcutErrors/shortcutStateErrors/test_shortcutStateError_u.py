"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.shortcutStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutStateError
    target = ShortcutTarget()
    mothers = (ClassStateError, ShortcutError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "shortcutStateError",
        "event": "shortcut state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut state error",
        "classDescription": "class contained all basic information/functinality of all shortcut state error of the core"
    }
