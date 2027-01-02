"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceComparisonEvents.interfaceComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_interfaceComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the InterfaceComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = InterfaceComparisonEvent
    target = InterfaceTarget()
    mothers = (ClassComparisonEvent, InterfaceEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "interfaceComparisonEvent",
        "event": "interface comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface comparison event",
        "classDescription": "class contained all basic information/functinality of an interface comparison event"
    }
