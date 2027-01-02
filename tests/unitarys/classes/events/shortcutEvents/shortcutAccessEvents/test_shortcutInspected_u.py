"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutAccessEvents.shortcutInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutInspected
    target = ShortcutTarget()
    mothers = (ShortcutAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "shortcutAccessEvent",
        "event": "shortcut inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut inspected event",
        "classDescription": "class contained all basic information/functinality of a shortcut inspected event"
    }
