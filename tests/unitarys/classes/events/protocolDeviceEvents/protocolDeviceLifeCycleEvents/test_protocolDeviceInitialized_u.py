"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceLifeCycleEvents.protocolDeviceInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceInitialized
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceLifeCycleEvent,)
    defaultValues = {
        "eventType": "protocolDeviceLifeCycleEvent",
        "event": "protocol device initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device initialized event",
        "classDescription": "class contained all basic information/functinality of a protocol device initialized event"
    }