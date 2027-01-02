"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStateEvents.shortcutModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutModificationDenied
    target = ShortcutTarget()
    mothers = (ShortcutStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "shortcutStateEvent",
        "event": "shortcut modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of shortcut modification denied event",
        "classDescription": "class contained all basic information/functinality of a shortcut modification denied event"
    }
