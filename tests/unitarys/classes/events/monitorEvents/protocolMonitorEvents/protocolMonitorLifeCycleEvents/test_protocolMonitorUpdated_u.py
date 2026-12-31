"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorLifeCycleEvents.protocolMonitorUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorUpdated
    target = ProtocolMonitorTarget()
    mothers = (MonitorUpdated, ProtocolMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "protocolMonitorLifeCycleEvent",
        "event": "protocol monitor updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor updated event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor updated event"
    }
