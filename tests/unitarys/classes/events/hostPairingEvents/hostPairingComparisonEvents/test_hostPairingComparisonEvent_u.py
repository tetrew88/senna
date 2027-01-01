"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingComparisonEvents.hostPairingComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_hostPairingComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the HostPairingComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = HostPairingComparisonEvent
    target = HostPairingTarget()
    mothers = (ClassComparisonEvent, HostPairingEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "hostPairingComparisonEvent",
        "event": "host pairing comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing comparison event",
        "classDescription": "class contained all basic information/functinality of a host pairing comparison event"
    }
