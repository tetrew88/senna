"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutLifeCycleErrors.failedCloneShortcut import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneShortcut_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneShortcut

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneShortcut
    target = ShortcutTarget()
    mothers = (ShortcutLifeCycleError,)
    defaultValues = {
        "eventType": "shortcutLifeCycleError",
        "event": "failed clone shortcut",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone shortcut error",
        "classDescription": "class contained all basic information/functinality of a failed clone shortcut error"
    }
