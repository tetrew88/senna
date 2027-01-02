"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutOperationErrors.failedMoveShortcut import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedMoveShortcut_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedMoveShortcut

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedMoveShortcut
    target = ShortcutTarget()
    mothers = (ShortcutOperationError,)
    defaultValues = {
        "shortcutOperation": "move",
        "eventType": "shortcutOperationError",
        "event": "failed move shortcut",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed move shortcut error",
        "classDescription": "class contained all basic information/functinality of a failed move shortcut error"
    }
