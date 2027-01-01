"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busComparisonEvents.busEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_busEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the BusEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = BusEqualityChecked
    target = BusTarget()
    mothers = (BusComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "busComparisonEvent",
        "event": "bus equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus equality checked event",
        "classDescription": "class contained all basic information/functinality of a bus equality checked event"
    }
