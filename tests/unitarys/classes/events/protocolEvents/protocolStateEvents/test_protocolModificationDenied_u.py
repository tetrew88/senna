"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStateEvents.protocolModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolModificationDenied
    target = ProtocolTarget()
    mothers = (ProtocolStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "protocolStateEvent",
        "event": "protocol modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of protocol modification denied event",
        "classDescription": "class contained all basic information/functinality of a protocol modification denied event"
    }