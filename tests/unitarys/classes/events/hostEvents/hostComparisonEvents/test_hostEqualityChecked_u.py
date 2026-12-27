"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostComparisonEvents.hostEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_hostEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the HostEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = HostEqualityChecked
    target = HostTarget()
    mothers = (HostComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "hostComparisonEvent",
        "event": "host equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host equality checked event",
        "classDescription": "class contained all basic information/functinality of a host equality checked event"
    }
