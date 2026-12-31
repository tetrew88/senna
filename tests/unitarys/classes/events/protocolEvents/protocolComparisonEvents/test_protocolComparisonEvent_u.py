"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolComparisonEvents.protocolComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_protocolComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ProtocolComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ProtocolComparisonEvent
    target = ProtocolTarget()
    mothers = (ClassComparisonEvent, ProtocolEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "protocolComparisonEvent",
        "event": "protocol comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol comparison event",
        "classDescription": "class contained all basic information/functinality of a protocol comparison event"
    }