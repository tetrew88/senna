"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolInformationChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolInformationChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolInformationChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolInformationChanged
    target = ProtocolTarget()
    mothers = (ProtocolOperationEvent,)
    defaultValues = {
        "protocolAction": "changeInformation",
        "protocolAttributeName": "",
        "protocolOldValue": "",
        "protocolNewValue": "",
        "eventType": "protocolOperationEvent",
        "event": "protocol information changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol information changed event",
        "classDescription": "class contained all basic information/functinality of a protocol information changed event"
    }