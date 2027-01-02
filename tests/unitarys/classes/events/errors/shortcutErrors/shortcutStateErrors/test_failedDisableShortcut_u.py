"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.failedDisableShortcut import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableShortcut_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableShortcut

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableShortcut
    target = ShortcutTarget()
    mothers = (ShortcutStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "shortcutStateError",
        "event": "failed disable shortcut",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable shortcut error",
        "classDescription": "class contained all basic information/functinality of a failed disable shortcut error"
    }
