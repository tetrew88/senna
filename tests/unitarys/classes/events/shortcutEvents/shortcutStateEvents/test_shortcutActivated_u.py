"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStateEvents.shortcutActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutActivated
    target = ShortcutTarget()
    mothers = (ShortcutStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "shortcutStateEvent",
        "event": "shortcut activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut activated event",
        "classDescription": "class contained all basic information/functinality of a shortcut activated event"
    }
