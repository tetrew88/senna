"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorEvent
    target = ProtocolMonitorTarget()
    mothers = (MonitorEvent,)
    defaultValues = {
        "eventType": "protocolMonitorEvent",
        "event": "protocol monitor event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor event",
        "classDescription": "class contained all basic information/functinality of all protocol monitor event of the core"
    }
