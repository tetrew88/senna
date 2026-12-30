"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceAccessEvents.protocolDeviceInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceInspected
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "protocolDeviceAccessEvent",
        "event": "protocol device inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device inspected event",
        "classDescription": "class contained all basic information/functinality of a protocol device inspected event"
    }