"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostComparisonEvents.hostComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_hostComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the HostComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = HostComparisonEvent
    target = HostTarget()
    mothers = (ClassComparisonEvent, HostEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "hostComparisonEvent",
        "event": "host comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host comparison event",
        "classDescription": "class contained all basic information/functinality of a host comparison event"
    }
