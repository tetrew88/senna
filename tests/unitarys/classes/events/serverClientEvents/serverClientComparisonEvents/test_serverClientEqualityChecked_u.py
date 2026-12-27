"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientComparisonEvents.serverClientEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_serverClientEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the ServerClientEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = ServerClientEqualityChecked
    target = ServerClientTarget()
    mothers = (ServerClientComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "serverClientComparisonEvent",
        "event": "server client equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client equality checked event",
        "classDescription": "class contained all basic information/functinality of a server client equality checked event"
    }
