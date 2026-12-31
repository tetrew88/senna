"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorLifeCycleEvents.protocolMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorTimeToLiveUpdated
    target = ProtocolMonitorTarget()
    mothers = (MonitorTimeToLiveUpdated, ProtocolMonitorLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "protocolMonitorLifeCycleEvent",
        "event": "protocol monitor time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor time to live updated event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor time to live updated event"
    }
