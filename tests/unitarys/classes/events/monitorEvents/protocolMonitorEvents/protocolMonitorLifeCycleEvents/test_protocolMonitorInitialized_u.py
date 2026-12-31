"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorLifeCycleEvents.protocolMonitorInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorInitialized
    target = ProtocolMonitorTarget()
    mothers = (MonitorInitialized, ProtocolMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "protocolMonitorLifeCycleEvent",
        "event": "protocol monitor initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor initialized event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor initialized event"
    }
