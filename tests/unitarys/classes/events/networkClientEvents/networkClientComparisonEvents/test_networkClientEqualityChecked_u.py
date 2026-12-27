"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientComparisonEvents.networkClientEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_networkClientEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = NetworkClientEqualityChecked
    target = NetworkClientTarget()
    mothers = (NetworkClientComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "networkClientComparisonEvent",
        "event": "network client equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client equality checked event",
        "classDescription": "class contained all basic information/functinality of a network client equality checked event"
    }
