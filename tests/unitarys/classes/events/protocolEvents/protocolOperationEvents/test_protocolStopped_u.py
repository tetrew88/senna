"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolStopped import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolStopped_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolStopped

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolStopped
    target = ProtocolTarget()
    mothers = (ProtocolOperationEvent,)
    defaultValues = {
        "protocolAction": "stop",
        "protocolAttributeName": "",
        "protocolOldValue": "",
        "protocolNewValue": "",
        "eventType": "protocolOperationEvent",
        "event": "protocol stopped",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol stopped event",
        "classDescription": "class contained all basic information/functinality of a protocol stopped event"
    }