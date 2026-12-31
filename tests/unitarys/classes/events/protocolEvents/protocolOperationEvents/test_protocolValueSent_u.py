"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolValueSent import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolValueSent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolValueSent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolValueSent
    target = ProtocolTarget()
    mothers = (ProtocolOperationEvent,)
    defaultValues = {
        "protocolAction": "sendValue",
        "protocolAttributeName": "",
        "protocolOldValue": "",
        "protocolNewValue": "",
        "eventType": "protocolOperationEvent",
        "event": "protocol value sent",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol value sent event",
        "classDescription": "class contained all basic information/functinality of a protocol value sent event"
    }