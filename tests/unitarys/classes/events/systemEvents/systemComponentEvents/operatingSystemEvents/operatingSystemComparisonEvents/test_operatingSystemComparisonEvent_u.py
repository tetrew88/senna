"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemComparisonEvents.operatingSystemComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_operatingSystemComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = OperatingSystemComparisonEvent
    target = OperatingSystemTarget()
    mothers = (SystemComponentComparisonEvent, OperatingSystemEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "operatingSystemComparisonEvent",
        "event": "operating system comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system comparison event",
        "classDescription": "class contained all basic information/functinality of an operating system comparison event"
    }
