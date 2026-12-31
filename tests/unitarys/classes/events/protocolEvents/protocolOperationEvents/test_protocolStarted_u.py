"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolStarted
    target = ProtocolTarget()
    mothers = (ProtocolOperationEvent,)
    defaultValues = {
        "protocolAction": "start",
        "protocolAttributeName": "",
        "protocolOldValue": "",
        "protocolNewValue": "",
        "eventType": "protocolOperationEvent",
        "event": "protocol started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol started event",
        "classDescription": "class contained all basic information/functinality of a protocol started event"
    }