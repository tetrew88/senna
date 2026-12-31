"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolReconnected import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolReconnected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolReconnected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolReconnected
    target = ProtocolTarget()
    mothers = (ProtocolOperationEvent,)
    defaultValues = {
        "protocolAction": "reconnect",
        "protocolAttributeName": "",
        "protocolOldValue": "",
        "protocolNewValue": "",
        "eventType": "protocolOperationEvent",
        "event": "protocol reconnected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol reconnected event",
        "classDescription": "class contained all basic information/functinality of a protocol reconnected event"
    }