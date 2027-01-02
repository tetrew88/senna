"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.failedLockShortcut import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockShortcut_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockShortcut

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockShortcut
    target = ShortcutTarget()
    mothers = (ShortcutStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "shortcutStateError",
        "event": "failed lock shortcut",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock shortcut error",
        "classDescription": "class contained all basic information/functinality of a failed lock shortcut error"
    }
