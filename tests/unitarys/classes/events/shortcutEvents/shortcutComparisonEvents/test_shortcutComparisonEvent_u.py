"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutComparisonEvents.shortcutComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_shortcutComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ShortcutComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ShortcutComparisonEvent
    target = ShortcutTarget()
    mothers = (ClassComparisonEvent, ShortcutEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "shortcutComparisonEvent",
        "event": "shortcut comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut comparison event",
        "classDescription": "class contained all basic information/functinality of a shortcut comparison event"
    }
