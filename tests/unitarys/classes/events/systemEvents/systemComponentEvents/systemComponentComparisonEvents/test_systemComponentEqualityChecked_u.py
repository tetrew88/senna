"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentComparisonEvents.systemComponentEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_systemComponentEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = SystemComponentEqualityChecked
    target = SystemComponentTarget()
    mothers = (SystemComponentComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "systemComponentComparisonEvent",
        "event": "system component equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component equality checked event",
        "classDescription": "class contained all basic information/functinality of a system component equality checked event"
    }
