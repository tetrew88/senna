"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorLifeCycleEvents.protocolMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorTimeToLiveResetted
    target = ProtocolMonitorTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (MonitorTimeToLiveResetted, ProtocolMonitorTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "protocolMonitorLifeCycleEvent",
        "event": "protocol monitor time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor time to live resetted event"
    }
