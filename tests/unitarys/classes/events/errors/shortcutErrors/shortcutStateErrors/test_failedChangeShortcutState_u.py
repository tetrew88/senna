"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.failedChangeShortcutState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeShortcutState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeShortcutState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeShortcutState
    target = ShortcutTarget()
    mothers = (ShortcutStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "shortcutStateError",
        "event": "failed change shortcut state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change shortcut state error",
        "classDescription": "class contained all basic information/functinality of a failed change shortcut state error"
    }
