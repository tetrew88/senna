"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolSearchStopped import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolSearchStopped_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolSearchStopped

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolSearchStopped
    target = ProtocolTarget()
    mothers = (ProtocolOperationEvent,)
    defaultValues = {
        "protocolAction": "stopSearch",
        "protocolAttributeName": "",
        "protocolOldValue": "",
        "protocolNewValue": "",
        "eventType": "protocolOperationEvent",
        "event": "protocol search stopped",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol search stopped event",
        "classDescription": "class contained all basic information/functinality of a protocol search stopped event"
    }