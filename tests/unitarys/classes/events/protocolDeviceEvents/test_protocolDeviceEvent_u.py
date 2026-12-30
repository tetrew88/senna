"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceEvent
    target = ProtocolDeviceTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "protocolDeviceEvent",
        "event": "protocol device event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device event",
        "classDescription": "class contained all basic information/functinality of all protocol device event of the core"
    }