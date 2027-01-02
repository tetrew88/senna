"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutLifeCycleErrors.failedCreateShortcut import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateShortcut_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateShortcut

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateShortcut
    target = ShortcutTarget()
    mothers = (ShortcutLifeCycleError,)
    defaultValues = {
        "eventType": "shortcutLifeCycleError",
        "event": "failed create shortcut",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create shortcut error",
        "classDescription": "class contained all basic information/functinality of a failed create shortcut error"
    }
