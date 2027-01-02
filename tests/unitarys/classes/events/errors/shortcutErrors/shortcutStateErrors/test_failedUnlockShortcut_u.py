"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.failedUnlockShortcut import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockShortcut_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockShortcut

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockShortcut
    target = ShortcutTarget()
    mothers = (ShortcutStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "shortcutStateError",
        "event": "failed unlock shortcut",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock shortcut error",
        "classDescription": "class contained all basic information/functinality of a failed unlock shortcut error"
    }
