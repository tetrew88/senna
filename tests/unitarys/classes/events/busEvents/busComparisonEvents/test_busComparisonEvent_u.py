"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busComparisonEvents.busComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_busComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the BusComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = BusComparisonEvent
    target = BusTarget()
    mothers = (ClassComparisonEvent, BusEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "busComparisonEvent",
        "event": "bus comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus comparison event",
        "classDescription": "class contained all basic information/functinality of a bus comparison event"
    }
