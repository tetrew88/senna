"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolAccessEvents.protocolInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolInspected
    target = ProtocolTarget()
    mothers = (ProtocolAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "protocolAccessEvent",
        "event": "protocol inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol inspected event",
        "classDescription": "class contained all basic information/functinality of a protocol inspected event"
    }