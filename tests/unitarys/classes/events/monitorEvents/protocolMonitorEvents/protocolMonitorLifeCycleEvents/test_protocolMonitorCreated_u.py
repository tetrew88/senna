"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorLifeCycleEvents.protocolMonitorCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorCreated
    target = ProtocolMonitorTarget()
    mothers = (MonitorCreated, ProtocolMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "protocolMonitorLifeCycleEvent",
        "event": "protocol monitor created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor created event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor created event"
    }
