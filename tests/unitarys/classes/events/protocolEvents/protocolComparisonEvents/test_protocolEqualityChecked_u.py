"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolComparisonEvents.protocolEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_protocolEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the ProtocolEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = ProtocolEqualityChecked
    target = ProtocolTarget()
    mothers = (ProtocolComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "protocolComparisonEvent",
        "event": "protocol equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol equality checked event",
        "classDescription": "class contained all basic information/functinality of a protocol equality checked event"
    }