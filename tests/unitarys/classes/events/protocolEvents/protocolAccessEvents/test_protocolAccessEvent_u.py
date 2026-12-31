"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolAccessEvents.protocolAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolAccessEvent
    target = ProtocolTarget()
    mothers = (ClassAccessEvent, ProtocolEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "protocolAccessEvent",
        "event": "protocol access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol access event",
        "classDescription": "class contained all basic information/functinality of a protocol access event"
    }