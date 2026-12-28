"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessComparisonEvents.sennaProcessEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_sennaProcessEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = SennaProcessEqualityChecked
    target = SennaProcessTarget()
    mothers = (ProcessEqualityChecked, SennaProcessComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "sennaProcessComparisonEvent",
        "event": "senna process equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process equality checked event",
        "classDescription": "class contained all basic information/functinality of a senna process equality checked event"
    }
