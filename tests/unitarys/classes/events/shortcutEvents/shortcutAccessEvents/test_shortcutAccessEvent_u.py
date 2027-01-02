"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutAccessEvents.shortcutAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutAccessEvent
    target = ShortcutTarget()
    mothers = (ClassAccessEvent, ShortcutEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "shortcutAccessEvent",
        "event": "shortcut access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut access event",
        "classDescription": "class contained all basic information/functinality of a shortcut access event"
    }
