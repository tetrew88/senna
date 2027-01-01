"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingComparisonEvents.hostPairingEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_hostPairingEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the HostPairingEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = HostPairingEqualityChecked
    target = HostPairingTarget()
    mothers = (HostPairingComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "hostPairingComparisonEvent",
        "event": "host pairing equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing equality checked event",
        "classDescription": "class contained all basic information/functinality of a host pairing equality checked event"
    }
