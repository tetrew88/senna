"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessComparisonEvents.externalProcessEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_externalProcessEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = ExternalProcessEqualityChecked
    target = ExternalProcessTarget()
    mothers = (ProcessEqualityChecked, ExternalProcessComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "externalProcessComparisonEvent",
        "event": "external process equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process equality checked event",
        "classDescription": "class contained all basic information/functinality of an external process equality checked event"
    }
