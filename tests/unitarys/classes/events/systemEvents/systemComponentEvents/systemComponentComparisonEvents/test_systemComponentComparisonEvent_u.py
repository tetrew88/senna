"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentComparisonEvents.systemComponentComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_systemComponentComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = SystemComponentComparisonEvent
    target = SystemComponentTarget()
    mothers = (ClassComparisonEvent, SystemComponentEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "systemComponentComparisonEvent",
        "event": "system component comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component comparison event",
        "classDescription": "class contained all basic information/functinality of a system component comparison event"
    }
