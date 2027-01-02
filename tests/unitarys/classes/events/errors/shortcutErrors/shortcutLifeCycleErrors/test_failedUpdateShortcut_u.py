"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutLifeCycleErrors.failedUpdateShortcut import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateShortcut_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateShortcut

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateShortcut
    target = ShortcutTarget()
    mothers = (ShortcutLifeCycleError,)
    defaultValues = {
        "eventType": "shortcutLifeCycleError",
        "event": "failed update shortcut",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update shortcut error",
        "classDescription": "class contained all basic information/functinality of a failed update shortcut error"
    }
