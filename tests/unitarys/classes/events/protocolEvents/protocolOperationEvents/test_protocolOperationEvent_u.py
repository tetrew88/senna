"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolOperationEvent
    target = ProtocolTarget()
    mothers = (ProtocolEvent,)
    defaultValues = {
        "protocolAction": "",
        "protocolAttributeName": "",
        "protocolOldValue": "",
        "protocolNewValue": "",
        "eventType": "protocolOperationEvent",
        "event": "protocol operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol operation event",
        "classDescription": "class contained all basic information/functinality of all protocol operation event of the core"
    }