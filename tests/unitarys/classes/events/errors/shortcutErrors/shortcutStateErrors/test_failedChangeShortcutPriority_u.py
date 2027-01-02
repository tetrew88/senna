"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.failedChangeShortcutPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeShortcutPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeShortcutPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeShortcutPriority
    target = ShortcutTarget()
    mothers = (ShortcutStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "shortcutStateError",
        "event": "failed change shortcut priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change shortcut priority error",
        "classDescription": "class contained all basic information/functinality of a failed change shortcut priority error"
    }
