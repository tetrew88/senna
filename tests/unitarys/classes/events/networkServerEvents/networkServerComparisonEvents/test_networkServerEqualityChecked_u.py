"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerComparisonEvents.networkServerEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_networkServerEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = NetworkServerEqualityChecked
    target = NetworkServerTarget()
    mothers = (NetworkServerComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "networkServerComparisonEvent",
        "event": "network server equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server equality checked event",
        "classDescription": "class contained all basic information/functinality of a network server equality checked event"
    }
