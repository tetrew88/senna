"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolComparisonEvents.protocolDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_protocolDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = ProtocolDiffChecked
    target = ProtocolTarget()
    mothers = (ProtocolComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "protocolComparisonEvent",
        "event": "protocol diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol diff checked event",
        "classDescription": "class contained all basic information/functinality of a protocol diff checked event"
    }