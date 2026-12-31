"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorLifeCycleEvents.protocolMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorLifeCycleEvent
    target = ProtocolMonitorTarget()
    mothers = (MonitorLifeCycleEvent, ProtocolMonitorEvent)
    defaultValues = {
        "eventType": "protocolMonitorLifeCycleEvent",
        "event": "protocol monitor life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor life cycle event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor life cycle event"
    }
