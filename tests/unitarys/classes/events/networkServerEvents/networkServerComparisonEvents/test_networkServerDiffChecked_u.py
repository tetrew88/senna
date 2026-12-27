"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerComparisonEvents.networkServerDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_networkServerDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = NetworkServerDiffChecked
    target = NetworkServerTarget()
    mothers = (NetworkServerComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "networkServerComparisonEvent",
        "event": "network server diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server diff checked event",
        "classDescription": "class contained all basic information/functinality of a network server diff checked event"
    }
