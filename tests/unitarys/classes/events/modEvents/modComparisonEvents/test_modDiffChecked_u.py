"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modComparisonEvents.modDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_modDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the ModDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = ModDiffChecked
    target = ModTarget()
    mothers = (ModComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "modComparisonEvent",
        "event": "mod diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod diff checked event",
        "classDescription": "class contained all basic information/functinality of a mod diff checked event"
    }
