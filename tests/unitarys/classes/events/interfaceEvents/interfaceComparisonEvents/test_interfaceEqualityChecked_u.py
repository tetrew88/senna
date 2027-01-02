"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceComparisonEvents.interfaceEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_interfaceEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the InterfaceEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = InterfaceEqualityChecked
    target = InterfaceTarget()
    mothers = (InterfaceComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "interfaceComparisonEvent",
        "event": "interface equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface equality checked event",
        "classDescription": "class contained all basic information/functinality of an interface equality checked event"
    }
