"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorOperationEvents.protocolMonitorStopped import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorStopped_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorStopped

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorStopped
    target = ProtocolMonitorTarget()
    mothers = (MonitorStopped, ProtocolMonitorOperationEvent)
    defaultValues = {
        "monitorAction": "stop",
        "eventType": "protocolMonitorOperationEvent",
        "event": "protocol monitor stopped",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor stopped event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor stopped event"
    }
