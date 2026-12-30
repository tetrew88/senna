"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceLifeCycleEvents.protocolDeviceLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceLifeCycleEvent
    target = ProtocolDeviceTarget()
    mothers = (ClassLifeCycleEvent, ProtocolDeviceEvent)
    defaultValues = {
        "eventType": "protocolDeviceLifeCycleEvent",
        "event": "protocol device life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device life cycle event",
        "classDescription": "class contained all basic information/functinality of a protocol device life cycle event"
    }