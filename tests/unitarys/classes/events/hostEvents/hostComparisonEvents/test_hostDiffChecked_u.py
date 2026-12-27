"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostComparisonEvents.hostDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_hostDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the HostDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = HostDiffChecked
    target = HostTarget()
    mothers = (HostComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "hostComparisonEvent",
        "event": "host diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host diff checked event",
        "classDescription": "class contained all basic information/functinality of a host diff checked event"
    }
