"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutComparisonEvents.shortcutEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_shortcutEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the ShortcutEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = ShortcutEqualityChecked
    target = ShortcutTarget()
    mothers = (ShortcutComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "shortcutComparisonEvent",
        "event": "shortcut equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut equality checked event",
        "classDescription": "class contained all basic information/functinality of a shortcut equality checked event"
    }
