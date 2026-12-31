"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorOperationEvents.protocolMonitorStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorStarted
    target = ProtocolMonitorTarget()
    mothers = (MonitorStarted, ProtocolMonitorOperationEvent)
    defaultValues = {
        "monitorAction": "start",
        "eventType": "protocolMonitorOperationEvent",
        "event": "protocol monitor started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor started event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor started event"
    }
