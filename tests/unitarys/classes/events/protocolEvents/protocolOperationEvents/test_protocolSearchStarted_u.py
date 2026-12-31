"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolSearchStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolSearchStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolSearchStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolSearchStarted
    target = ProtocolTarget()
    mothers = (ProtocolOperationEvent,)
    defaultValues = {
        "protocolAction": "startSearch",
        "protocolAttributeName": "",
        "protocolOldValue": "",
        "protocolNewValue": "",
        "eventType": "protocolOperationEvent",
        "event": "protocol search started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol search started event",
        "classDescription": "class contained all basic information/functinality of a protocol search started event"
    }