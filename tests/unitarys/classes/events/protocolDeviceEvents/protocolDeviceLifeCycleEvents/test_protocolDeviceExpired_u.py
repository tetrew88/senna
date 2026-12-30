"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceLifeCycleEvents.protocolDeviceExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceExpired
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceLifeCycleEvent,)
    defaultValues = {
        "eventType": "protocolDeviceLifeCycleEvent",
        "event": "protocol device expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device expired event",
        "classDescription": "class contained all basic information/functinality of a protocol device expired event"
    }