"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modComparisonEvents.modComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_modComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ModComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ModComparisonEvent
    target = ModTarget()
    mothers = (ClassComparisonEvent, ModEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "modComparisonEvent",
        "event": "mod comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod comparison event",
        "classDescription": "class contained all basic information/functinality of a mod comparison event"
    }
