"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorLifeCycleEvents.protocolMonitorExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorExpired
    target = ProtocolMonitorTarget()
    mothers = (MonitorExpired, ProtocolMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "protocolMonitorLifeCycleEvent",
        "event": "protocol monitor expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor expired event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor expired event"
    }
