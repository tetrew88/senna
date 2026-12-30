"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceStateEvents.protocolDeviceActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceActivated
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "protocolDeviceStateEvent",
        "event": "protocol device activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device activated event",
        "classDescription": "class contained all basic information/functinality of a protocol device activated event"
    }