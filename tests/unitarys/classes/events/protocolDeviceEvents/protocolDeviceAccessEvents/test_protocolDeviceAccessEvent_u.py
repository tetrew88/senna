"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceAccessEvents.protocolDeviceAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceAccessEvent
    target = ProtocolDeviceTarget()
    mothers = (ClassAccessEvent, ProtocolDeviceEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "protocolDeviceAccessEvent",
        "event": "protocol device access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device access event",
        "classDescription": "class contained all basic information/functinality of a protocol device access event"
    }