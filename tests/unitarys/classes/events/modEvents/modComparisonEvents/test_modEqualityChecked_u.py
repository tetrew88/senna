"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modComparisonEvents.modEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_modEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the ModEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = ModEqualityChecked
    target = ModTarget()
    mothers = (ModComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "modComparisonEvent",
        "event": "mod equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod equality checked event",
        "classDescription": "class contained all basic information/functinality of a mod equality checked event"
    }
