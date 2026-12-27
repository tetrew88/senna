"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientComparisonEvents.serverClientComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_serverClientComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ServerClientComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ServerClientComparisonEvent
    target = ServerClientTarget()
    mothers = (ClassComparisonEvent, ServerClientEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "serverClientComparisonEvent",
        "event": "server client comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client comparison event",
        "classDescription": "class contained all basic information/functinality of a server client comparison event"
    }
