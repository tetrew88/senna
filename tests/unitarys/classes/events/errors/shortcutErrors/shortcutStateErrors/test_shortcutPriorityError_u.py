"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.shortcutPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutPriorityError
    target = ShortcutTarget()
    mothers = (ShortcutStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "shortcutStateError",
        "event": "shortcut priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of shortcut priority error",
        "classDescription": "class contained all basic information/functinality of a shortcut priority error"
    }
