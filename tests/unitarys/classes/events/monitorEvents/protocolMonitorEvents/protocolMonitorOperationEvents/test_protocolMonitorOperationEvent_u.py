"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorOperationEvents.protocolMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorOperationEvent
    target = ProtocolMonitorTarget()
    mothers = (MonitorOperationEvent, ProtocolMonitorEvent)
    defaultValues = {
        "monitorAction": "",
        "eventType": "protocolMonitorOperationEvent",
        "event": "protocol monitor operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor operation event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor operation event"
    }
