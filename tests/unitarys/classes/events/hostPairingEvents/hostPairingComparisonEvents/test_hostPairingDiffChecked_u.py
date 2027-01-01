"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingComparisonEvents.hostPairingDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_hostPairingDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the HostPairingDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = HostPairingDiffChecked
    target = HostPairingTarget()
    mothers = (HostPairingComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "hostPairingComparisonEvent",
        "event": "host pairing diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing diff checked event",
        "classDescription": "class contained all basic information/functinality of a host pairing diff checked event"
    }
