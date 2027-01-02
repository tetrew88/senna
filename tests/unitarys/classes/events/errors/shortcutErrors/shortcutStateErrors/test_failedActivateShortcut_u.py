"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.failedActivateShortcut import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateShortcut_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateShortcut

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateShortcut
    target = ShortcutTarget()
    mothers = (ShortcutStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "shortcutStateError",
        "event": "failed activate shortcut",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate shortcut error",
        "classDescription": "class contained all basic information/functinality of a failed activate shortcut error"
    }
