"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostComparisonEvents.sennaHostEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_sennaHostEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the SennaHostEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = SennaHostEqualityChecked
    target = SennaHostTarget()
    mothers = (HostEqualityChecked, SennaHostComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "sennaHostComparisonEvent",
        "event": "senna host equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host equality checked event",
        "classDescription": "class contained all basic information/functinality of a senna host equality checked event"
    }
