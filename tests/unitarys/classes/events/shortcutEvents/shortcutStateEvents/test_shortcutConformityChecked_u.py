"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStateEvents.shortcutConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutConformityChecked
    target = ShortcutTarget()
    mothers = (ShortcutStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "shortcutStateEvent",
        "event": "shortcut conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut conformity checked event",
        "classDescription": "class contained all basic information/functinality of a shortcut conformity checked event"
    }
