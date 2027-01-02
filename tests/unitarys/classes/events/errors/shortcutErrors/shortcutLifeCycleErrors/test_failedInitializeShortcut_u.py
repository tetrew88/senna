"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutLifeCycleErrors.failedInitializeShortcut import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeShortcut_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeShortcut

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeShortcut
    target = ShortcutTarget()
    mothers = (ShortcutLifeCycleError,)
    defaultValues = {
        "eventType": "shortcutLifeCycleError",
        "event": "failed initialize shortcut",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize shortcut error",
        "classDescription": "class contained all basic information/functinality of a failed initialize shortcut error"
    }
