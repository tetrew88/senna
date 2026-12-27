"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientComparisonEvents.networkClientDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_networkClientDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = NetworkClientDiffChecked
    target = NetworkClientTarget()
    mothers = (NetworkClientComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "networkClientComparisonEvent",
        "event": "network client diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client diff checked event",
        "classDescription": "class contained all basic information/functinality of a network client diff checked event"
    }
