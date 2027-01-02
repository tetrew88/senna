"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutComparisonEvents.shortcutDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_shortcutDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the ShortcutDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = ShortcutDiffChecked
    target = ShortcutTarget()
    mothers = (ShortcutComparisonEvent,)
    hiddenAttributes = ("shortcutTarget",)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "shortcutComparisonEvent",
        "event": "shortcut diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut diff checked event",
        "classDescription": "class contained all basic information/functinality of a shortcut diff checked event"
    }
